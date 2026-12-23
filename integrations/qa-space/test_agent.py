"""Проверки команд без сетевого доступа и реальных учётных данных."""
import base64
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import agent


class ClientTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.args = SimpleNamespace(project_id='p', feature_id='f', category='qa',
                                    filename='Functional TC.md', version='1.0',
                                    cases=False, replace=None, dry_run=False)
        self.args.file = Path(directory.name) / self.args.filename
        self.raw = '**Версия:** 1.0\n**Статус:** Согласован\n'.encode()
        self.args.file.write_bytes(self.raw)
        self.data = 'data:application/octet-stream;base64,' + base64.b64encode(self.raw).decode()
        self.doc = {'file': {'name': self.args.filename, 'data': self.data}, 'link': ''}
        self.listing = {'qa': [{'index': 3, 'document': self.doc}], 'archive': [], 'analytics': []}

    def test_upload_and_preview(self):
        path, data = agent.build_upload(self.args)
        self.assertEqual(path, '/api/agent/documents')
        self.assertNotIn('cases', data)
        self.args.cases = self.args.dry_run = True
        self.args.replace = '0.9'
        path, data = agent.build_upload(self.args)
        self.assertEqual(path, '/api/agent/documents/import')
        self.assertTrue(data['cases'] and data['dry_run'])
        self.assertEqual(data['replace'], '0.9')
        self.assertEqual(base64.b64decode(data['content_base64']), self.raw)

    def test_invalid_upload(self):
        self.args.file.write_bytes('**Статус:** Черновик\n## 1. Проверки\n'.encode() + self.raw)
        with self.assertRaises(RuntimeError):
            agent.build_upload(self.args)
        self.args.file.write_bytes(self.raw)
        self.args.cases = True
        self.args.feature_id = None
        with self.assertRaises(RuntimeError):
            agent.build_upload(self.args)

    def test_versions_without_attachment_output(self):
        self.doc['file']['data'] = '/api/attachments/' + 'a' * 64
        request = Mock(side_effect=[self.listing, {'data': self.data}])
        result = agent.list_documents(request, self.args)
        self.assertEqual(result['qa'][0]['version'], '1.0')
        self.assertNotIn('data', str(result))
        self.assertIn('feature_id=f', request.call_args_list[0].args[1])

    def test_archive_uses_exact_object_and_verifies(self):
        archive = {'id': 'a', 'category': 'qa', 'document': self.doc}
        request = Mock(side_effect=[self.listing, {'archive_id': 'a'}, {'qa': [], 'archive': [archive]}])
        self.assertEqual(agent.archive(request, self.args)['archive_id'], 'a')
        method, path, body = request.call_args_list[1].args
        self.assertEqual((method, path), ('POST', '/api/agent/documents/archive'))
        self.assertEqual(body['index'], 3)
        self.assertEqual(body['document'], self.doc)

    def test_wrong_version_prevents_archive(self):
        self.args.version = '0.1'
        request = Mock(return_value=self.listing)
        with self.assertRaises(RuntimeError):
            agent.archive(request, self.args)
        self.assertEqual(request.call_count, 1)

    def test_conflict_refreshes_without_retry(self):
        request = Mock(side_effect=[self.listing, RuntimeError('409'), self.listing])
        with self.assertRaisesRegex(RuntimeError, '409'):
            agent.archive(request, self.args)
        self.assertEqual([call.args[0] for call in request.call_args_list], ['GET', 'POST', 'GET'])

    def test_archive_without_confirmation_fails(self):
        request = Mock(side_effect=[self.listing, {'archive_id':'a'}, self.listing])
        with self.assertRaisesRegex(RuntimeError, 'не подтверждён'):
            agent.archive(request, self.args)


if __name__ == '__main__':
    unittest.main()

import unittest
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path
import tempfile
import manager

class SelectionTests(unittest.TestCase):
    def test_selection(self):
        candidates=[dict(repo='owner/repo',path=f'{i}/SKILL.md',commit='a'*40,stars=1,score=50,description='test',url='https://github.com/owner/repo') for i in range(2)]
        a=SimpleNamespace(task='test',repo=[],max_results=15,json=False,list_only=False,select='2',strict=False)
        def stage(repo,commit,path,dest):
            (dest/'SKILL.md').write_text('test')
            return 'test-skill','test',[]
        with tempfile.TemporaryDirectory() as d, patch.object(manager.gh,'discover',return_value=candidates), patch.object(manager.gh,'stage',side_effect=stage) as mock:
            manager.choose_github(a,[Path(d)])
            self.assertEqual(mock.call_args.args[2],'1/SKILL.md')
            self.assertTrue((Path(d)/'test-skill'/'SKILL.md').exists())
            a.select='0'
            mock.reset_mock()
            manager.choose_github(a,[Path(d)])
            mock.assert_not_called()

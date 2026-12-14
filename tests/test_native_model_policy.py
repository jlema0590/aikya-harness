"""Installation consumers must receive the approved per-role native models."""
import json
from pathlib import Path
import tempfile
import unittest

from aikya.installation import facade as install
from aikya.routing.policy import auxiliary_ready, resolved_agent_model, validated

ROOT = Path(__file__).resolve().parents[1]


def model(path):
    return next(line.split(':', 1)[1].strip() for line in path.read_text().splitlines()
                if line.startswith('model:'))


class NativeModelPolicyTests(unittest.TestCase):
    def install_project(self, root):
        answers = json.loads((ROOT / 'examples/new-next-react.json').read_text())
        answers['deployment'] = 'kubernetes'
        install.install(root, install.validated(answers, root), {'modules': []})

    def test_fresh_install_routes_native_agents_without_enabling_semantic_router(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.install_project(root)
            expected = {
                'architect': 'opus', 'planner': 'opus', 'cloud-architect': 'opus',
                'developer': 'sonnet', 'frontend-engineer': 'sonnet',
                'backend-engineer': 'sonnet', 'mobile-engineer': 'sonnet',
                'qa-reviewer': 'sonnet', 'security-reviewer': 'sonnet',
                'nextjs-developer': 'sonnet', 'code-reviewer': 'sonnet',
                'test-engineer': 'sonnet', 'docker-developer': 'sonnet',
                'documentation-maintainer': 'haiku', 'repository-reader': 'haiku',
                'git-operator': 'haiku',
            }
            for name, wanted in expected.items():
                with self.subTest(agent=name):
                    self.assertEqual(wanted, model(root / '.claude/agents' / (name + '.md')))
            policy = validated(json.loads((root / '.aikya/model-policy.json').read_text()))
            self.assertFalse(auxiliary_ready(policy))
            self.assertFalse((root / '.claude/agents/aikya-auxiliary-analyzer.md').exists())
            settings = json.loads((root / '.claude/settings.json').read_text())
            self.assertEqual('opusplan', settings['model'])

    def test_custom_policy_applies_to_base_and_catalog_agents(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / '.aikya/model-policy.json'
            path.parent.mkdir()
            policy = {'schema_version': 2, 'planning_model': 'sonnet',
                      'routine_model': 'opus', 'utility_model': 'sonnet'}
            path.write_text(json.dumps(policy))
            self.install_project(root)
            for name, wanted in {'architect': 'sonnet', 'cloud-architect': 'sonnet',
                                 'developer': 'opus', 'nextjs-developer': 'opus',
                                 'repository-reader': 'sonnet'}.items():
                self.assertEqual(wanted, model(root / '.claude/agents' / (name + '.md')))
            self.assertEqual(policy, json.loads(path.read_text()))

    def test_reinstall_preserves_custom_agent_policy_and_host_model(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            agent = root / '.claude/agents/developer.md'
            agent.parent.mkdir(parents=True)
            custom_agent = '---\nname: developer\nmodel: opus\n---\nCustom development instructions.\n'
            agent.write_text(custom_agent)
            settings = root / '.claude/settings.json'
            settings.write_text(json.dumps({'model': 'opus', 'effortLevel': 'high'}))
            policy = root / '.aikya/model-policy.json'
            policy.parent.mkdir()
            legacy = {'schema_version': 1, 'routine_model': 'inherit'}
            policy.write_text(json.dumps(legacy))
            for _ in range(2):
                self.install_project(root)
                self.assertEqual(custom_agent, agent.read_text())
                self.assertEqual(legacy, json.loads(policy.read_text()))
                self.assertEqual('opus', json.loads(settings.read_text())['model'])
                self.assertEqual('high', json.loads(settings.read_text())['effortLevel'])

    def test_resolved_roles_share_the_native_model_policy(self):
        policy = validated(None)
        expected = {'planner': 'opus', 'orchestrator': 'opus', 'architect': 'opus',
                    'cloud-architect': 'opus', 'clean-architecture-architect': 'opus',
                    'developer': 'sonnet', 'security-reviewer': 'sonnet',
                    'repository-reader': 'haiku', 'git-operator': 'haiku',
                    'documentation-maintainer': 'haiku'}
        for role, wanted in expected.items():
            with self.subTest(role=role):
                self.assertEqual(wanted, resolved_agent_model(role, policy))
        self.assertFalse(auxiliary_ready(policy))
        legacy = validated({'schema_version': 1})
        self.assertEqual('inherit', resolved_agent_model('developer', legacy))
        self.assertEqual('inherit', resolved_agent_model('cloud-architect', legacy))


if __name__ == '__main__':
    unittest.main()

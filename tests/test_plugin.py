"""Offline checks for manifests and the runnable examples in the skill."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "tenderwell-agent"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class PluginTests(unittest.TestCase):
    def test_marketplaces(self):
        codex = load(PACKAGE / ".codex-plugin/plugin.json")
        claude = load(PACKAGE / ".claude-plugin/plugin.json")
        self.assertEqual(codex["version"], claude["version"])
        self.assertRegex(codex["version"], r"^\d+\.\d+\.\d+$")
        for directory, manifest in [(".agents/plugins", codex), (".claude-plugin", claude)]:
            with self.subTest(directory=directory):
                marketplace = load(ROOT / directory / "marketplace.json")
                self.assertEqual(marketplace["name"], "tenderwell")
                self.assertEqual(manifest["name"], PACKAGE.name)
                entries = [p for p in marketplace["plugins"] if p["name"] == manifest["name"]]
                self.assertEqual(len(entries), 1)
                entry = entries[0]
                source = entry["source"]
                if manifest is codex:
                    self.assertEqual(source["source"], "local")
                    self.assertEqual(entry["policy"]["authentication"], "ON_INSTALL")
                    source = source["path"]
                else:
                    self.assertEqual(entry["version"], manifest["version"])
                self.assertEqual((ROOT / source).resolve(), PACKAGE)
        self.assertEqual((PACKAGE / codex["skills"]).resolve(), PACKAGE / "skills")
        self.assertEqual((PACKAGE / codex["mcpServers"]).resolve(), PACKAGE / ".mcp.json")


    def test_server_configs(self):
        server = load(PACKAGE / ".mcp.json")["mcpServers"]["tenderwell"]
        self.assertEqual(server["type"], "http")
        self.assertEqual(server["url"], "https://tenderwell.com/mcp")
        auth = server["extensions"]["com.openai"]["auth"]
        self.assertEqual(auth["type"], "oauth")
        self.assertEqual(auth["client"]["mode"], "dcr")
        self.assertEqual(auth["resource"], server["url"])
        for field, route in [("authorization", "authorize"), ("registration", "register"), ("token", "token")]:
            self.assertEqual(auth[field + "Url"], server["url"] + "/oauth/" + route)
        gemini = load(PACKAGE / "configs/gemini.settings.json")["mcpServers"]["tenderwell"]
        self.assertEqual(gemini["httpUrl"], server["url"])

    def test_skill_examples(self):
        # Replay the documented cases against the ID fields of the MCP schemas.
        # The first item is a reduced searchTenders response. Organization and
        # restricted IDs are synthetic. No account or network is needed.
        skill = (PACKAGE / "skills/tenderwell-mcp/SKILL.md").read_text(encoding="utf-8")
        examples = re.findall(r'^\| `(\{.*?\})` \| `(\w+)` \| (.*?) \|$', skill, re.M)
        keys = {"readTender": "tenderId", "readOrganization": "organizationId"}
        covered = set()
        for raw, tool, result in examples:
            with self.subTest(tool=tool, item=raw):
                field = json.loads(raw)["id"]
                if isinstance(field, dict):
                    if field.get("paywall") or field.get("anonymized"):
                        self.assertEqual(result, "Skip")
                        covered.add("restricted")
                        continue
                    field = field["data"]
                self.assertIs(type(field), int)
                args = json.loads(result.strip("`"))
                self.assertIs(type(args[keys[tool]]), int)
                self.assertEqual(args, {keys[tool]: field})
                covered.add(tool)
        self.assertEqual(covered, set(keys) | {"restricted"})

"""Integration test for intent expansion and `video-frame --info --json` (VK-113, D-196)."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from vidkit.project.impl.cli import main


class TestVk113IntentIntegration(unittest.TestCase):
    def test_vk113_video_frame_info_json_includes_intent_expansion(self):
        """VK-113: `video-frame --info --no-image --json` emits `intent_expansion` for intent scenes."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "VP-999_intent"
            root.mkdir()
            Image.new("RGB", (1920, 1080), (40, 60, 80)).save(root / "va01.png")
            (root / "voice.wav").write_bytes(b"")
            # generate 1.0s silent wav via wave module
            import math, struct, wave
            with wave.open(str(root / "voice.wav"), "wb") as wf:
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(16000)
                wf.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * i / 16000))) for i in range(16000)))
            (root / "script.md").write_text("# Script\n\n## 2. Scenes\n### SC-1\n- **Lời đọc:** Hello.\n", encoding="utf-8")
            (root / "subs.srt").write_text("1\n00:00:00,000 --> 00:00:01,000\nHello.\n", encoding="utf-8")
            (root / "project.json").write_text(json.dumps({
                "id": "VP-999", "name": "intent-test", "niche": "AMN-13", "lang": "en",
                "composition": {"width": 1920, "height": 1080, "fps": 10},
                "inputs": {"script": "script.md", "scenes": "scenes.json", "voice": "voice.wav", "subtitles": "subs.srt", "images": ".", "sounds": "."},
                "output": "out.mkv",
            }), encoding="utf-8")
            (root / "scenes.json").write_text(json.dumps({
                "version": 1,
                "pictures": {"VA-01": "va01.png"},
                "pack": {"moves": {"pull": {"of": "picture", "from": 0.9, "to": 1.0}}, "moods": {"night": {"strength": 0.4}}},
                "registry": {"pictures": {"VA-01": {"size": [1920, 1080]}}},
                "scenes": [{"name": "SC-1", "source": "Test", "shots": [{"until": "end", "picture": {"id": "VA-01", "move": "pull"}, "mood": "night"}]}],
            }), encoding="utf-8")
            import io, contextlib
            repo_root = Path(__file__).resolve().parents[4].parent
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = main(["video-frame", str(root), "--repo", str(repo_root), "--at", "0.2", "--info", "--no-image", "--json"])
            self.assertEqual(code, 0)
            env = json.loads(buf.getvalue())
            self.assertEqual(env["status"], "ok")
            self.assertIn("intent_expansion", env["frames"][0])
            self.assertEqual([e["fx"] for e in env["frames"][0]["intent_expansion"]], ["FX-02", "FX-26"])

            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                code2 = main(["video-motion", str(root), "--repo", str(repo_root), "--json"])
            self.assertEqual(code2, 0, buf2.getvalue())
            env2 = json.loads(buf2.getvalue())
            self.assertEqual(env2["status"], "ok")
            self.assertIn("motion", env2)
            self.assertEqual(env2["motion"]["scenes"][0]["name"], "SC-1")

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
import edit_review as review


class EditReviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.pack = self.root / "package"
        self.pack.mkdir()
        self.video = self.pack / "v.mp4"
        self.video.write_bytes(b"v")
        self.sha = hashlib.sha256(b"v").hexdigest()
        self.srt = self.root / "edit.srt"
        self.srt.write_text("1\n00:00:01,000 --> 00:00:02,000\n你好\n\n"
                            "2\n00:00:07,000 --> 00:00:07,200\n时间很短\n", encoding="utf8")
        for name in ("portrait.jpg", "landscape.png"):
            (self.pack / name).write_bytes(b"image")
        (self.pack / "发布清单.txt").write_text("v.mp4 视频号 抖音 小红书 X YouTube", encoding="utf8")
        for site in ("抖音", "视频号", "小红书"):
            self.copy(site, ("短" if site == "视频号" else "") +
                      "标题（单独复制）\n这一步对吗？\n\n正文\n看，这里\n00:01 动作")
        self.copy("X", "先看操作。00:01 点击。00:10 完成")
        self.copy("YouTube", "标题\n这是标题\n说明\n演示\n00:00 开始\n00:10 点击\n00:20 结果")
        mock = patch.object(review, "probe", side_effect=lambda p: {
            self.video: (1920, 1080, 30., True), self.pack / "portrait.jpg": (300, 400, None, False),
            self.pack / "landscape.png": (400, 300, None, False)}[p])
        self.probe = mock.start()
        self.addCleanup(mock.stop)

    def copy(self, site, value):
        (self.pack / f"{site}-发布文案.txt").write_text(value, encoding="utf-8-sig")

    def check(self):
        return review.inspect_edit(self.pack, self.srt, self.sha)

    def test_clean_and_review_only(self):
        result = self.check()
        self.assertFalse(result["errors"])
        self.assertIn("gap", str(result["watch"]))
        self.assertIn("brief", str(result["watch"]))
        self.assertNotIn("时间很短", str(result))
        self.assertEqual(result["subtitles"], 2)
        self.assertFalse(review.inspect_edit(self.video)["errors"])

    def test_title_fields_and_x(self):
        self.copy("视频号", "短标题\n错,了\n正文\n内容")
        self.copy("抖音", "标题\n" + "字" * 19 + " A\n正文\n内容")
        self.copy("X", "字" * 141)
        errors = str(self.check()["errors"])
        for label in ("视频号", "抖音", "X"):
            self.assertIn(label, errors)

    def test_stale_nodes_and_youtube_tail(self):
        self.copy("X", "00:01 开头。00:30 不存在")
        self.copy("小红书", "标题\n问题\n正文\n00:10 甲\n00:08 乙")
        self.copy("YouTube", "标题\n观察\n说明\n00:00 开始\n00:10 点击\n00:21 结果")
        errors = str(self.check()["errors"])
        for label in ("X", "小红书", "YouTube"):
            self.assertIn(label, errors)

    def test_asset_mismatch(self):
        (self.pack / "私人记录.txt").touch()
        (self.pack / "portrait.jpg").unlink()
        (self.pack / "X-发布文案.txt").unlink()
        self.video.write_bytes(b"changed")
        self.probe.side_effect = lambda _: (400, 300, 30., False)
        errors = str(self.check()["errors"])
        for label in ("extra", "cover", "X", "sha256", "audio"):
            self.assertIn(label, errors)

    def test_srt_overlap_beyond_end_and_invalid(self):
        self.srt.write_text("1\n00:00:00,000 --> 00:00:02,000\n首句\n\n"
                            "2\n00:00:01,900 --> 00:00:30,100\n后句\n\nbroken", encoding="utf8")
        errors = str(self.check()["errors"])
        self.assertIn("invalid SRT", errors)
        self.srt.write_text("1\n00:00:29,000 --> 00:00:30,100\n结束\n", encoding="utf8")
        self.assertIn("duration", str(self.check()["errors"]))

    def test_unverified_and_missing_material(self):
        self.assertFalse(review.inspect_edit(self.video)["hash_verified"])
        self.assertTrue(self.check()["hash_verified"])
        self.srt.unlink()
        (self.pack / "发布清单.txt").write_text("旧版本", encoding="utf8")
        errors = str(self.check()["errors"])
        self.assertIn("SRT", errors)
        self.assertIn("guide", errors)

    def test_optional_nodes_and_inclusive_limits(self):
        self.copy("抖音", "标题\n" + "字" * 18 + " A\n正文\n不放时间码")
        self.copy("X", "字" * 140)
        self.copy("YouTube", "标题\n演示\n说明\n普通说明")
        self.assertFalse(self.check()["errors"])

    def test_two_masters_block(self):
        (self.pack / "other.mp4").touch()
        self.assertTrue(self.check()["errors"])

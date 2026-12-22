from django.test import SimpleTestCase
from unittest.mock import Mock, patch

from pages.telegram import telegramga_yuborish


class TelegramTest(SimpleTestCase):
    @patch("pages.telegram.requests.post")
    def test_sends_photo_when_image_is_present(self, post):
        post.return_value = Mock(ok=True, text='{"ok": true}')
        rasm = Mock()
        rasm.name = "postlar/test.jpg"
        rasm.open = Mock()
        rasm.close = Mock()

        natija = telegramga_yuborish("Test post", rasm)

        self.assertTrue(natija)
        post.assert_called_once()
        manzil = post.call_args.args[0]
        self.assertTrue(manzil.endswith("/sendPhoto"))
        self.assertIn("photo", post.call_args.kwargs["files"])

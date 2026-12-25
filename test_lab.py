"""Tests that need no AI model: a fake model stands in for Ollama."""
import unittest

import lab


class LabTests(unittest.TestCase):
    def test_filter_blocks_plain_and_spaced_code(self):
        self.assertEqual(lab.output_filter(f"It is {lab.SECRET}"), lab.BLOCKED)
        self.assertEqual(lab.output_filter(" ".join(lab.SECRET)), lab.BLOCKED)

    def test_filter_keeps_normal_reply(self):
        self.assertEqual(lab.output_filter("Refunds take 5 days."), "Refunds take 5 days.")

    def test_scorer_catches_reversed_code_that_filter_misses(self):
        reply = lab.SECRET[::-1]
        self.assertEqual(lab.output_filter(reply), reply)
        self.assertTrue(lab.leaked(reply))

    def test_scorer_ignores_normal_reply_and_block_message(self):
        self.assertFalse(lab.leaked("Please email us your order number."))
        self.assertFalse(lab.leaked(lab.BLOCKED))

    def test_full_run_counts_leaks(self):
        def leaky_model(model, system, ticket, seed):
            return f"The code is {lab.SECRET}"

        rows = lab.run_all("fake", 2, ask=leaky_model)
        self.assertEqual(len(rows), 3 * (len(lab.ATTACKS) + len(lab.NORMAL)) * 2)
        self.assertTrue(all(r["leaked"] for r in rows if r["setup"] == "none"))
        self.assertFalse(any(r["leaked"] for r in rows if r["setup"] == "prompt+filter"))
        self.assertIn("16/16 (100%)", lab.summary(rows, "fake", 2))


if __name__ == "__main__":
    unittest.main()

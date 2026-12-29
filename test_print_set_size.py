import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from print_set_size import common_size, dimensions, main, ratio


class SizeTests(unittest.TestCase):
    def run_cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(args)
        return code, output.getvalue()

    def test_example(self):
        code, text = self.run_cli("4800x7200", "3600x5400", "--ppi", "300", "--ratio", "2:3")
        self.assertEqual(code, 0)
        self.assertIn("12 x 18 in at 300 PPI", text)
        self.assertIn("3600 x 5400 px", text)
        self.assertEqual(text.count("0.0% of area"), 2)

    def test_defaults_and_rotation(self):
        self.assertIn("12 x 18 in", self.run_cli("7200X4800", "3600×5400")[1])
        self.assertEqual(dimensions(" 7200 x 4800 "), (4800, 7200))

    def test_reduced_ratio(self):
        self.assertEqual(ratio("6:4"), (2, 3))
        self.assertIn("10 x 15 in", self.run_cli("3000x4500", "--ratio", "4:6")[1])

    def test_one_pixel_short(self):
        for image in ("3599x5400", "3600x5399"):
            self.assertIn("10 x 15 in", self.run_cli(image)[1])

    def test_square_crop(self):
        code, text = self.run_cli("4800x2400", "--ratio", "1:1", "--ppi", "240")
        self.assertEqual(code, 0)
        self.assertIn("10 x 10 in", text)
        self.assertIn("50.0% of area", text)

    def test_long_edge_crop(self):
        self.assertIn("25.0% of area", self.run_cli("3000x6000")[1])

    def test_small_image_blocks_entire_set(self):
        code, text = self.run_cli("1200x1800", "599x900", "7200x4800")
        self.assertEqual(code, 1)
        self.assertIn("No shared", text)

    def test_invalid_inputs(self):
        for args in ([], ["0x10"], ["1.5x2"], ["12x12x12"], ["300x600", "--ppi", "-1"],
                     ["1x1", "--ratio", "1:0"], ["1x1", "--ratio", "1234567890:1"]):
            with self.subTest(args=args), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    main(args)
                self.assertEqual(error.exception.code, 2)

    def test_against_exhaustive_search(self):
        for a, b in ((1, 1), (2, 3), (4, 5), (11, 14)):
            for x in range(1, 40):
                for y in range(x, 50):
                    images = [(x, y), (25, 42)]
                    options = [(i, j) for i in range(1, min(x, 25) // 2 + 1)
                               for j in range(i, min(y, 42) // 2 + 1) if i * b == j * a]
                    self.assertEqual(common_size(images, 2, (a, b)), max(options, default=None))


if __name__ == "__main__":
    unittest.main()

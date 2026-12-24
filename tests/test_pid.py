import unittest

from firmware.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional(self):
        pid = PIDController(2.0, 0.0, 0.0)
        result = pid.update(10, 7, 0.1)
        self.assertAlmostEqual(result, 6.0)

    def test_integral(self):
        pid = PIDController(0.0, 1.0, 0.0)
        result = pid.update(5, 0, 1.0)
        self.assertAlmostEqual(result, 5.0)

    def test_derivative(self):
        pid = PIDController(0.0, 0.0, 1.0)
        pid.update(10, 0, 1.0)
        result = pid.update(10, 2, 1.0)
        self.assertAlmostEqual(result, -2.0)

    def test_output_limits(self):
        pid = PIDController(
            100.0, 0.0, 0.0,
            output_limits=(-10.0, 10.0)
        )
        result = pid.update(10, 0, 0.1)
        self.assertEqual(result, 10.0)

    def test_reset(self):
        pid = PIDController(0.0, 1.0, 0.0)
        pid.update(5, 0, 1.0)
        pid.reset()
        result = pid.update(5, 0, 1.0)
        self.assertAlmostEqual(result, 5.0)

    def test_invalid_dt(self):
        pid = PIDController(1.0, 0.0, 0.0)

        with self.assertRaises(ValueError):
            pid.update(10, 0, 0)

    def test_anti_windup(self):
        pid = PIDController(
            2.0, 1.0, 0.0,
            output_limits=(-10.0, 10.0)
        )

        first_output = pid.update(10, 0, 1.0)

        self.assertEqual(first_output, 10.0)
        self.assertEqual(pid.integral, 0.0)

        second_output = pid.update(0, 0, 1.0)

        self.assertEqual(second_output, 0.0)

if __name__ == "__main__":
    unittest.main()

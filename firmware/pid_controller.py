class PIDController:
    """PID controller dengan output limits dan anti-windup."""

    def __init__(self, kp, ki, kd, output_limits=(-100.0, 100.0)):
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)

        self.min_output, self.max_output = output_limits

        if self.min_output >= self.max_output:
            raise ValueError("Batas output tidak valid.")

        self.integral = 0.0
        self.previous_error = None

    def reset(self):
        """Mengatur ulang kondisi internal PID."""
        self.integral = 0.0
        self.previous_error = None

    def update(self, setpoint, measurement, dt):
        """Menghitung keluaran PID dengan perlindungan anti-windup."""
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari nol.")

        error = setpoint - measurement

        proportional = self.kp * error

        if self.previous_error is None:
            derivative = 0.0
        else:
            derivative = self.kd * (error - self.previous_error) / dt

        # Hitung kandidat integral dan output.
        candidate_integral = self.integral + error * dt

        candidate_output = (
            proportional
            + self.ki * candidate_integral
            + derivative
        )

        # Conditional integration: cegah integral memperparah saturasi.
        pushes_above_limit = (
            candidate_output > self.max_output
            and self.ki * error > 0
        )

        pushes_below_limit = (
            candidate_output < self.min_output
            and self.ki * error < 0
        )

        if not pushes_above_limit and not pushes_below_limit:
            self.integral = candidate_integral

        output = (
            proportional
            + self.ki * self.integral
            + derivative
        )

        output = max(self.min_output, min(self.max_output, output))

        self.previous_error = error

        return output

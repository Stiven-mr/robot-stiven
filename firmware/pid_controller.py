class PIDController:
    """PID controller dasar dengan batas keluaran."""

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
        """Menghitung keluaran PID berdasarkan data pengukuran."""
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari nol.")

        error = setpoint - measurement

        proportional = self.kp * error

        # PID dasar: integral belum menggunakan anti-windup.
        self.integral += error * dt
        integral = self.ki * self.integral

        if self.previous_error is None:
            derivative = 0.0
        else:
            derivative = self.kd * (error - self.previous_error) / dt

        output = proportional + integral + derivative

        # Membatasi keluaran, tetapi integral tetap terakumulasi.
        output = max(self.min_output, min(self.max_output, output))

        self.previous_error = error

        return output

"""Pengendali PID sederhana untuk kecepatan motor.

Letakkan file ini di folder firmware/.
"""


class PID:
    def __init__(self, kp, ki, kd, out_min=-1.0, out_max=1.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        """Hitung keluaran kendali untuk satu langkah waktu dt (detik)."""
        error = setpoint - measurement

        self.integral += error * dt
                # Anti-windup: batasi integral agar suku I tidak melebihi batas keluaran
        if self.ki > 0:
            self.integral = max(self.out_min / self.ki,
                                min(self.out_max / self.ki, self.integral))
        derivative = (error - self.prev_error) / dt if dt > 0 else 0.0
        self.prev_error = error

        output = self.kp * error + self.ki * self.integral + self.kd * derivative

        # Saturasi keluaran
        return max(self.out_min, min(self.out_max, output))

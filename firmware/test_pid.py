"""Unit test PID. Letakkan di folder firmware/ (sejajar dengan pid.py)."""

import pytest
from pid import PID


def test_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0, out_min=-100, out_max=100)
    assert pid.update(setpoint=10, measurement=7, dt=0.1) == pytest.approx(6.0)


def test_saturasi_keluaran():
    pid = PID(kp=10.0, ki=0.0, kd=0.0, out_min=-1.0, out_max=1.0)
    assert pid.update(setpoint=100, measurement=0, dt=0.1) == 1.0
    assert pid.update(setpoint=-100, measurement=0, dt=0.1) == -1.0


def test_integral_menumpuk():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-100, out_max=100)
    pid.update(setpoint=1, measurement=0, dt=1.0)
    out = pid.update(setpoint=1, measurement=0, dt=1.0)
    assert out == pytest.approx(2.0)

def test_anti_windup():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-1.0, out_max=1.0)
    for _ in range(1000):
        pid.update(setpoint=100, measurement=0, dt=0.1)
    assert pid.integral <= 1.0 + 1e-9    

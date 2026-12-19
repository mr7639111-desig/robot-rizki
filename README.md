# robot-rizki

Repositori praktikum pendahuluan Version Control dan DevOps untuk Robotika.

## Isi
- `firmware/pid.py` : pengendali PID sederhana
- `firmware/test_pid.py` : unit test PID
- `.github/workflows/robot-ci.yml` : pipeline CI (menjalankan pytest)

## Menjalankan test
```bash
pip install pytest
pytest firmware -v
```

## Struktur
```
hardware/  firmware/  ros2_ws/src/  docker/  docs/  .github/workflows/
```

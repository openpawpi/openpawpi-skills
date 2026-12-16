# Local Face Recognition Greeting (`local_face_greeting`)

Triggers an on-device face match on Raspberry Pi 5 when someone asks **"Who am I?"** and greets recognized people by name.

- **Privacy-first**: Face embeddings stay locally on the Raspberry Pi 5; no photos are uploaded to the cloud.
- **Core integration**: Powered by OpenPawPi Core's `vision/face_id.py` (OpenCV YuNet + SFace).

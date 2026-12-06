import time
import httpx

BASE = "http://localhost:8000/api"
email = f"smoke-{int(time.time())}@example.com"
with httpx.Client(timeout=20) as client:
    health = client.get(f"{BASE}/health").json()
    register = client.post(f"{BASE}/auth/register", json={"email": email, "name": "스모크 테스트", "password": "test-password-123"})
    register.raise_for_status()
    token = register.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    persona = client.post(f"{BASE}/personas", headers=headers, json={
        "name": "민수", "relationship_name": "친구", "description": "오래된 친구", "consent_confirmed": True
    })
    persona.raise_for_status()
    pid = persona.json()["id"]
    chat_text = """[민수] [오후 10:31] 머해ㅋㅋㅋㅋ
[세은] [오후 10:31] 그냥 누워있어 넌?
[민수] [오후 10:32] 나도 누워있지ㅋㅋㅋ 오늘 뭐했어
[세은] [오후 10:32] 나 오늘 진짜 힘들었어 ㅠㅠ
[민수] [오후 10:33] 왜왜 먼일인데 ㅠ 말해봐
[민수] [오후 10:35] 밥은 먹었고?
"""
    upload = client.post(f"{BASE}/personas/{pid}/upload", headers=headers,
                         files={"file": ("sample.txt", chat_text.encode("utf-8"), "text/plain")},
                         data={"target_sender": "민수"})
    upload.raise_for_status()
    reply = client.post(f"{BASE}/personas/{pid}/messages", headers=headers, json={"content": "나 오늘 힘들었어"})
    reply.raise_for_status()
    listed = client.get(f"{BASE}/personas", headers=headers)
    listed.raise_for_status()
    print({"health": health["status"], "imported": upload.json()["imported_count"],
           "personas": len(listed.json()), "reply": reply.json()["assistant"]["content"]})

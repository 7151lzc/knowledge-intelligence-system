import uuid

# 所有聊天历史（内存版）
chat_sessions = {}


def create_session():
    session_id = str(uuid.uuid4())

    chat_sessions[session_id] = []

    return session_id


def add_message(session_id, role, content):

    if session_id not in chat_sessions:
        chat_sessions[session_id] = []

    chat_sessions[session_id].append(
        {
            "role": role,
            "content": content
        }
    )


def get_history(session_id):

    return chat_sessions.get(session_id, [])


def get_all_sessions():

    result = []

    for sid, history in chat_sessions.items():

        if history:

            title = history[0]["content"][:20]

        else:

            title = "新会话"

        result.append(
            {
                "session_id": sid,
                "title": title
            }
        )

    return result
import redis
import json
import os
from dotenv import load_dotenv

load_dotenv()

class ShortTermMemory:
    def __init__(self, user_id="default"):
        redis_url = os.getenv("UPSTASH_REDIS_URL")
        if not redis_url:
            raise ValueError("UPSTASH_REDIS_URL not found in .env")
        self.client = redis.Redis.from_url(
            redis_url,
            password=os.getenv("UPSTASH_REDIS_TOKEN"),
            decode_responses=True
        )
        self.key = f"coolbot:short_term:{user_id}"
        self.ttl = 3600  # 1 hour

    def add_message(self, role, content):
        try:
            msg = json.dumps({"role": role, "content": content})
            self.client.rpush(self.key, msg)
            self.client.expire(self.key, self.ttl)
        except redis.exceptions.RedisError as e:
            print(f"[Redis Error] {e}")

    def get_context(self):
        try:
            msgs = self.client.lrange(self.key, 0, -1)
            return "\n".join(
                f"{json.loads(m)['role']}: {json.loads(m)['content']}" for m in msgs
            )
        except:
            return ""

    def clear(self):
        try:
            self.client.delete(self.key)
        except:
            pass

class LongTermMemory:
    def __init__(self, filename="long_term_memory.json"):
        self.filename = filename
        if not os.path.exists(filename):
            with open(filename, "w") as f:
                json.dump({}, f)

    def save_info(self, category, content):
        with open(self.filename, "r") as f:
            data = json.load(f)
        if category not in data:
            data[category] = []
        if content not in data[category]:
            data[category].append(content)
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)

    def get_info(self, category):
        with open(self.filename, "r") as f:
            data = json.load(f)
        return data.get(category, [])

    def clear(self):
        with open(self.filename, "w") as f:
            json.dump({}, f)

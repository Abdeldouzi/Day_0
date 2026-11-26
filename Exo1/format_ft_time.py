from datetime import datetime
import time

now = datetime.now()
timestamp = int(time.time())
print(f"seconds since January 1, 1970:{timestamp} or {timestamp:.2e} in scientific notation")
print(f"{now.strftime("%b %d %Y")}")
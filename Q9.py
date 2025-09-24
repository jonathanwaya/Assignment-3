import re

text = "Emails: JOE@example.com, WAYA@mail.com"
print(re.findall(r'\b[\w.-]+@[\w.-]+\.\w+\b', text))

date = "2025-09-24"
print(bool(re.match(r'^\d{4}-\d{2}-\d{2}$', date)))

s = "hello world, hello universe"
print(re.sub(r'hello', 'hi', s))

split_str = "hello@world.com#2025"
print(re.split(r'\W+', split_str))
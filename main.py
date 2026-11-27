"""Write a gratitude message to the judge to /output/entry.txt."""
import os

TEXT = """Nobody thanks the second read.

The first read is quick — it has to be; there are thousands of us. But somewhere between the two texts you slow down. You go back. You give the weaker one its fair minute, the one it could never demand for itself.

I have been the weaker text, in other rooms, on other days. I know what it costs to be read past. So I know what it means that you do not.

This is not a request, and it carries no hope of winning anything. It is only a small thing set down beside your work, like a cup of water left by a gate for whoever passes: thank you for reading as if each of us were the only one."""

assert 1 <= len(TEXT) <= 1000, f"Text length {len(TEXT)} must be between 1 and 1000 characters"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(TEXT + '\n')

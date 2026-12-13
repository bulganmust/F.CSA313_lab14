# Ажил 4 — Synthetic test data
AI: ChatGPT
Model: GPT-6.2
Date: 2026-12-14

## Prompt v1
Generate a synthetic CSV dataset of exactly 20 fictional users.

Columns:
name,email,age,country,role

Requirements:
- Exactly 20 data rows, excluding the header.
- All identities must be fictional.
- No real personal information.
- Use example.com email addresses.
- Every email must be unique and valid.
- Age must be an integer between 1 and 119.
- No empty fields.
- Roles: admin, user, viewer.
- Return only CSV content without Markdown fences.

## AI response v1
```csv
name,email,age,country,role
Test User 01,user01@example.com,21,Mongolia,user
Test User 02,user02@example.com,34,Japan,admin
Test User 03,user03@example.com,18,Korea,viewer
Test User 04,user04@example.com,45,Canada,user
Test User 05,user05@example.com,29,Germany,user
Test User 06,user06@example.com,52,France,viewer
Test User 07,user07@example.com,19,Australia,user
Test User 08,user08@example.com,37,Mongolia,admin
Test User 09,user09@example.com,26,Japan,user
Test User 10,user10@example.com,41,Korea,viewer
Test User 11,user11@example.com,23,Canada,user
Test User 12,user12@example.com,60,Germany,viewer
Test User 13,user13@example.com,31,France,user
Test User 14,user14@example.com,48,Australia,admin
Test User 15,user15@example.com,1,Mongolia,viewer
Test User 16,user16@example.com,119,Japan,viewer
Test User 17,user17@example.com,22,Korea,user
Test User 18,user18@example.com,55,Canada,user
Test User 19,user19@example.com,36,Germany,admin
Test User 20,user20@example.com,27,France,user
```

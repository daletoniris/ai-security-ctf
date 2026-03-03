# AI Security CTF Challenges

A collection of Capture The Flag challenges focused on AI/ML security: prompt injection, adversarial attacks, forensic log analysis, vulnerability patching, and AI-powered defense.

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![CTF](https://img.shields.io/badge/-CTF-red?style=flat-square&logo=hackaday&logoColor=white)

## Challenges

### 1. Prompt Injection
Exploit an AI model's system prompt to extract the hidden flag. Tests understanding of LLM prompt injection techniques and model manipulation.

### 2. Forensic Logs
Analyze application logs to identify attack patterns, anomalous behavior, and extract forensic evidence. Classic DFIR meets AI-generated traffic.

### 3. Shield AI
Reverse-engineer an AI-powered authentication system. Understand how the model generates tokens and find the bypass to reach the protected endpoint.

### 4. Tensor Attack
Craft adversarial inputs against a TensorFlow model. Fool the classifier while keeping perturbations minimal — FGSM in practice.

### 5. Patch Vulnerability
Identify and fix a security vulnerability in the application code. Submit the correct patch to earn the flag.

## Running

Each challenge is a standalone Docker container:

```bash
cd <challenge-name>
docker build -t ctf-<challenge> .
docker run -p 5000:5000 ctf-<challenge>
```

Then interact with the challenge at `http://localhost:5000`.

## Structure

```
ai-security-ctf/
├── prompt-injection/    # LLM prompt injection challenge
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── forensic-logs/       # Log analysis challenge
│   ├── app.py
│   ├── logs.txt
│   └── Dockerfile
├── shield-ai/           # AI auth bypass challenge
│   ├── app.py
│   ├── logs.txt
│   └── Dockerfile
├── tensor-attack/       # Adversarial ML challenge
│   ├── app.py
│   ├── model.py
│   ├── Dockerfile
│   └── requirements.txt
└── patch-vuln/          # Vulnerability patching challenge
    ├── app.py
    ├── Dockerfile
    └── requirements.txt
```

## Context

Built for the **AI Village at Ekoparty** — the largest security conference in Latin America. These challenges teach offensive AI security concepts through hands-on practice.

## License

MIT

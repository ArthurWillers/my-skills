# Identificação e Resolução de CAPTCHA

## Passo 1 — Identifique sempre o tipo de CAPTCHA primeiro

**Nunca recomende ou use um solver sem saber o tipo exato de CAPTCHA.** CAPTCHAs diferentes exigem solvers diferentes, e nem todos os serviços suportam todos os tipos.

Ao encontrar um CAPTCHA:

1. Peça ao usuário uma captura de tela (screenshot) dele
2. Identifique o tipo pela aparência visual + código-fonte da página
3. Verifique se o solver suporta esse tipo (consulte a tabela de compatibilidade abaixo)
4. Só então recomende e implemente

---

## Guia de identificação de CAPTCHA

### Pela aparência visual

| O que você vê | Tipo de CAPTCHA | Notas |
|---|---|---|
| Caixa de seleção "I'm not a robot" + grade de imagens | **reCAPTCHA v2** | Mais comum. A caixa aciona o challenge de imagens |
| Nenhum elemento visível, challenge invisível | **reCAPTCHA v3** | Baseado em pontuação (score), sem interação do usuário |
| Challenge de imagem + áudio, logo do hCaptcha | **hCaptcha** | Usado por Cloudflare, Discord e muitos sites da UE |
| Challenge giratório/flutuante com marca da Cloudflare | **Cloudflare Turnstile** | Mais recente, verificação comportamental baseada em JS |
| Clique nas imagens que correspondem à descrição | **Arkose Labs (FunCaptcha)** | Usado por Facebook, Xbox, Roblox |
| Arraste o controle deslizante para completar o quebra-cabeça | **GeeTest v3/v4** | Comum em sites chineses e alguns portais da UE |
| Digite o texto de uma imagem distorcida | **Text CAPTCHA (clássico)** | Legado, facilmente resolvível com OCR |
| "Prove you're human" com análise comportamental | **AWS WAF CAPTCHA** | Usa challenge de áudio/visual |
| Logo "K" da Kasada no canto | **Kasada** | Comportamental, sem solver padrão |

### Pelo código-fonte da página

```python
import re, requests

def identify_captcha_from_html(html: str) -> str:
    checks = {
        "reCAPTCHA v2": [r"recaptcha", r"google\.com/recaptcha", r"grecaptcha\.render"],
        "reCAPTCHA v3": [r"grecaptcha\.execute", r"recaptcha.*v3"],
        "hCaptcha": [r"hcaptcha\.com", r"hcaptcha-widget", r"h-captcha"],
        "Cloudflare Turnstile": [r"turnstile\.cloudflare\.com", r"cf-turnstile"],
        "Arkose Labs": [r"arkoselabs\.com", r"funcaptcha", r"enforcement\.arkoselabs"],
        "GeeTest": [r"geetest", r"gt\.js", r"initGeetest"],
        "AWS WAF CAPTCHA": [r"aws-waf-captcha", r"AwsWafCaptcha"],
        "Kasada": [r"kasada", r"2ZqA\.js"],
    }
    lower = html.lower()
    for name, patterns in checks.items():
        if any(re.search(p, lower) for p in patterns):
            return name
    return "Unknown CAPTCHA"

html = requests.get("https://target.com").text
print(identify_captcha_from_html(html))
```

---

## Compatibilidade das plataformas de solver

Sempre verifique o suporte antes de recomendar. Esta tabela reflete o suporte conhecido em 2026:

| Tipo de CAPTCHA | 2captcha | CapSolver | Anti-Captcha | DeathByCaptcha | Notas |
|---|:---:|:---:|:---:|:---:|---|
| reCAPTCHA v2 | ✅ | ✅ | ✅ | ✅ | Suporte universal |
| reCAPTCHA v3 | ✅ | ✅ | ✅ | ✅ | Precisa dos parâmetros `action` + `min_score` |
| hCaptcha | ✅ | ✅ | ✅ | ✅ | Precisa de `sitekey` + URL da página |
| Cloudflare Turnstile | ✅ | ✅ | ✅ | ❌ | Mais recente, nem todos os serviços suportam |
| Arkose Labs | ✅ | ✅ | ✅ | ❌ | Caro, baixa taxa de sucesso |
| GeeTest v3 | ✅ | ✅ | ✅ | ✅ | Precisa dos parâmetros `gt` + `challenge` |
| GeeTest v4 | ✅ | ✅ | ❌ | ❌ | Muito mais difícil, maior taxa de falha |
| AWS WAF CAPTCHA | ❌ | ✅ | ❌ | ❌ | CapSolver `AntiAwsWafTask` |
| DataDome | ❌ | ✅ | ❌ | ❌ | CapSolver tem uma task para DataDome; ainda exige proxy + UA correspondentes |
| Kasada | ❌ | ⚠️ | ❌ | ❌ | Proof-of-work; apenas especialista/gerenciado, instável via solvers genéricos |
| Text/Image CAPTCHA | ✅ | ✅ | ✅ | ✅ | Operadores humanos ou OCR |

**O CapSolver é baseado em IA/ML** (não em operadores humanos como 2Captcha/Anti-Captcha clássicos), por isso é rápido em challenges do tipo token — Turnstile e reCAPTCHA v3 normalmente resolvem em **menos de 3s**. Sua API é **compatível com 2Captcha**, então migrar entre os dois costuma ser só trocar a URL base.

**Quando nenhum suportar (Kasada, F5/Shape, DataDome difícil):** use um managed unblocker que resolva o challenge internamente — Zyte API, Bright Data Web Unlocker, ZenRows. Veja `networking/proxy-providers.md`.

---

## Extraindo parâmetros de CAPTCHA da página

Antes de chamar um solver, você precisa do `sitekey` e da URL da página:

```python
import re
from bs4 import BeautifulSoup

def extract_captcha_params(html: str, page_url: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    params = {"page_url": page_url}

    # reCAPTCHA v2
    tag = soup.find("div", class_="g-recaptcha")
    if tag:
        params["type"] = "recaptcha_v2"
        params["sitekey"] = tag.get("data-sitekey", "")
        return params

    # reCAPTCHA v3
    m = re.search(r'grecaptcha\.execute\(["\']([^"\']+)["\']', html)
    if m:
        params["type"] = "recaptcha_v3"
        params["sitekey"] = m.group(1)
        m2 = re.search(r'action["\']?\s*:\s*["\']([^"\']+)["\']', html)
        params["action"] = m2.group(1) if m2 else "submit"
        return params

    # hCaptcha
    tag = soup.find(attrs={"data-hcaptcha-sitekey": True}) or soup.find(class_="h-captcha")
    if tag:
        params["type"] = "hcaptcha"
        params["sitekey"] = tag.get("data-sitekey") or tag.get("data-hcaptcha-sitekey", "")
        return params

    # Cloudflare Turnstile
    tag = soup.find(class_="cf-turnstile") or soup.find(attrs={"data-sitekey": True})
    if tag and "turnstile" in html.lower():
        params["type"] = "turnstile"
        params["sitekey"] = tag.get("data-sitekey", "")
        return params

    return {"type": "unknown"}
```

---

## Integração com 2captcha

Documentação: https://2captcha.com/api-docs

```python
import requests, time

class TwoCaptchaSolver:
    BASE = "https://2captcha.com"

    def __init__(self, api_key: str):
        self.key = api_key

    def solve_recaptcha_v2(self, sitekey: str, page_url: str) -> str:
        r = requests.post(f"{self.BASE}/in.php", data={
            "key": self.key, "method": "userrecaptcha",
            "googlekey": sitekey, "pageurl": page_url, "json": 1,
        })
        task_id = r.json()["request"]
        return self._wait(task_id)

    def solve_recaptcha_v3(self, sitekey: str, page_url: str, action: str = "submit", min_score: float = 0.5) -> str:
        r = requests.post(f"{self.BASE}/in.php", data={
            "key": self.key, "method": "userrecaptcha", "version": "v3",
            "googlekey": sitekey, "pageurl": page_url,
            "action": action, "min_score": min_score, "json": 1,
        })
        task_id = r.json()["request"]
        return self._wait(task_id)

    def solve_hcaptcha(self, sitekey: str, page_url: str) -> str:
        r = requests.post(f"{self.BASE}/in.php", data={
            "key": self.key, "method": "hcaptcha",
            "sitekey": sitekey, "pageurl": page_url, "json": 1,
        })
        task_id = r.json()["request"]
        return self._wait(task_id)

    def solve_turnstile(self, sitekey: str, page_url: str) -> str:
        r = requests.post(f"{self.BASE}/in.php", data={
            "key": self.key, "method": "turnstile",
            "sitekey": sitekey, "pageurl": page_url, "json": 1,
        })
        task_id = r.json()["request"]
        return self._wait(task_id)

    def _wait(self, task_id: str, max_wait: int = 120) -> str:
        for _ in range(max_wait // 5):
            time.sleep(5)
            r = requests.get(f"{self.BASE}/res.php", params={
                "key": self.key, "action": "get", "id": task_id, "json": 1,
            })
            data = r.json()
            if data["status"] == 1:
                return data["request"]
            if data["request"] not in ("CAPCHA_NOT_READY", "CAPTCHA_NOT_READY"):
                raise RuntimeError(f"Solver error: {data['request']}")
        raise TimeoutError(f"CAPTCHA not solved in {max_wait}s")
```

---

## Integração com CapSolver

Documentação: https://docs.capsolver.com

```python
import requests, time

class CapSolver:
    BASE = "https://api.capsolver.com"

    def __init__(self, api_key: str):
        self.key = api_key

    def _create_task(self, task: dict) -> str:
        r = requests.post(f"{self.BASE}/createTask", json={"clientKey": self.key, "task": task})
        data = r.json()
        if data.get("errorId"):
            raise RuntimeError(f"CapSolver error: {data.get('errorDescription')}")
        return data["taskId"]

    def _get_result(self, task_id: str, max_wait: int = 120) -> dict:
        for _ in range(max_wait // 5):
            time.sleep(5)
            r = requests.post(f"{self.BASE}/getTaskResult", json={"clientKey": self.key, "taskId": task_id})
            data = r.json()
            if data["status"] == "ready":
                return data["solution"]
        raise TimeoutError("CapSolver timeout")

    def solve_recaptcha_v2(self, sitekey: str, page_url: str) -> str:
        tid = self._create_task({"type": "ReCaptchaV2Task", "websiteURL": page_url, "websiteKey": sitekey})
        return self._get_result(tid)["gRecaptchaResponse"]

    def solve_hcaptcha(self, sitekey: str, page_url: str) -> str:
        tid = self._create_task({"type": "HCaptchaTask", "websiteURL": page_url, "websiteKey": sitekey})
        return self._get_result(tid)["gRecaptchaResponse"]

    def solve_turnstile(self, sitekey: str, page_url: str) -> str:
        tid = self._create_task({"type": "AntiTurnstileTask", "websiteURL": page_url, "websiteKey": sitekey})
        return self._get_result(tid)["token"]

    def solve_aws_waf(self, sitekey: str, page_url: str) -> str:
        tid = self._create_task({"type": "AntiAwsWafTask", "websiteURL": page_url, "websiteKey": sitekey})
        return self._get_result(tid)["cookie"]
```

---

## Enviando o token de CAPTCHA para o site

Depois de resolver, injete o token no formulário ou na chamada de API:

```python
# reCAPTCHA / hCaptcha — inject into form POST
token = solver.solve_recaptcha_v2(sitekey, page_url)
r = session.post("https://site.com/submit", data={
    "username": "user",
    "password": "pass",
    "g-recaptcha-response": token,   # reCAPTCHA
    # "h-captcha-response": token,   # hCaptcha
})

# Via Playwright (fill hidden field, then submit)
page.evaluate(f'document.getElementById("g-recaptcha-response").value = "{token}"')
page.click("button[type='submit']")
```

---

## Referência de custo (aproximada, 2026)

| Tipo de CAPTCHA | 2captcha | CapSolver | Notas |
|---|---|---|---|
| reCAPTCHA v2 | ~$1.00/1000 | ~$0.80/1000 (→$0.65 em volume) | Mais comum |
| reCAPTCHA v3 | ~$2.00/1000 | ~$1.50/1000 | Custo mais alto |
| hCaptcha | ~$2.00/1000 | ~$1.50/1000 | |
| Turnstile | ~$1.00/1000 | ~$1.20/1000 | Resolve em <3s (CapSolver) |
| GeeTest v4 | ~$4.00/1000 | ~$1.20/1000 | |
| Arkose Labs | ~$4.00/1000 | ~$3.00/1000 | Baixa taxa de sucesso |
| DataDome | — | cotação por volume | Task de token; combine com proxy/UA correspondentes |

**Sempre informe o custo ao usuário antes de implementar.** Exemplo: "Este site usa hCaptcha. Resolver 10.000 CAPTCHAs = ~$15–20 com 2captcha."

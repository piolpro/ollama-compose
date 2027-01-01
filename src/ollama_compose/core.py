import json


def finding(rule, severity, message, path=None):
    return {"rule": rule, "severity": severity, "message": message, "path": path}


def validate_stack(config):
    findings = []
    if not isinstance(config, dict):
        return [finding("OC000", "error", "stack configuration must be an object")]
    models = config.get("models")
    if not isinstance(models, list) or not models:
        findings.append(finding("OC001", "error", "models must be a non-empty list", "models"))
        models = []
    names = set()
    for index, model in enumerate(models):
        path = "models[{}]".format(index)
        if not isinstance(model, dict):
            findings.append(finding("OC002", "error", "model entry must be an object", path))
            continue
        name = model.get("name")
        if not isinstance(name, str) or not name.strip():
            findings.append(finding("OC003", "error", "model name is required", path + ".name"))
        elif name in names:
            findings.append(finding("OC004", "error", "duplicate model name '{}'".format(name), path + ".name"))
        else:
            names.add(name)
    ports = []
    for service, key in (("ollama", "port"),):
        value = config.get(service, {}).get(key, 11434) if isinstance(config.get(service, {}), dict) else 11434
        if type(value) is not int or value < 1 or value > 65535:
            findings.append(finding("OC005", "error", "{} port must be 1..65535".format(service), service + "." + key))
        else:
            ports.append(value)
    if len(ports) != len(set(ports)):
        findings.append(finding("OC006", "error", "host port conflict", "ports"))
    return findings


def yaml_quote(value):
    return json.dumps(str(value))


def render_compose(config):
    ollama = config.get("ollama", {}) if isinstance(config.get("ollama", {}), dict) else {}
    port = ollama.get("port", 11434)
    volume = ollama.get("volume", "ollama-models")
    lines = [
        "services:",
        "  ollama:",
        "    image: ollama/ollama:latest",
        "    container_name: ollama-compose",
        "    restart: unless-stopped",
        "    ports:",
        "      - \"{}:11434\"".format(port),
        "    volumes:",
        "      - {}:/root/.ollama".format(volume),
    ]
    environment = ollama.get("environment", {})
    if environment:
        lines.append("    environment:")
        for key in sorted(environment):
            lines.append("      {}: {}".format(key, yaml_quote(environment[key])))
    lines.extend(["volumes:", "  {}:".format(volume)])
    models = [x.get("name") for x in config.get("models", []) if isinstance(x, dict) and x.get("name")]
    if models:
        lines.extend(["", "# Pull after startup:"])
        for model in models:
            lines.append("#   ollama pull {}".format(model))
    return "\n".join(lines) + "\n"


def load_stack(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)

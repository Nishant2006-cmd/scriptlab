import re

def format_story(text):
    text = text.lower()

    # Split on keywords
    tokens = re.split(r"(fade in|fade out|exterior|interior|character|dialogue|cut to|intercut|parenthetical|shot)", text)

    formatted = []
    i = 0
    while i < len(tokens):
        token = tokens[i].strip()
        if not token:
            i += 1
            continue

        if token == "fade in":
            formatted.append("FADE IN:\n")
        elif token == "fade out":
            formatted.append("\nFADE OUT.\n")
        elif token == "exterior":
            scene = tokens[i+1].strip().upper()
            formatted.append(f"\nEXT. {scene}\n")
            i += 1
        elif token == "interior":
            scene = tokens[i+1].strip().upper()
            formatted.append(f"\nINT. {scene}\n")
            i += 1
        elif token == "character":
            name = tokens[i+1].strip().upper()
            formatted.append(f"\n                    {name}")
            i += 1
        elif token == "dialogue":
            line = tokens[i+1].strip()
            formatted.append(f"\n          {line}\n")
            i += 1
        elif token == "parenthetical":
            note = tokens[i+1].strip()
            formatted.append(f"\n          ({note})\n")
            i += 1
        elif token == "cut to":
            formatted.append("\n                              CUT TO:\n")
        elif token == "intercut":
            formatted.append("\nINTERCUT PHONE CONVERSATION\n")
        elif token == "shot":
            shot = tokens[i+1].strip().upper()
            formatted.append(f"\n{shot}\n")
            i += 1
        else:
            # Action lines
            formatted.append(f"{token}\n")
        i += 1

    return "".join(formatted)

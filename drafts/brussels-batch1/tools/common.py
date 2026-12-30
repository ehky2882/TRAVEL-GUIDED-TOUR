TOURS = []
def T(slug, title, tts_title, subtitle, address, coord, sources, notes, body):
    TOURS.append(dict(slug=slug, title=title, tts_title=tts_title, subtitle=subtitle, address=address,
                      coord=coord, sources=sources.split(), notes=notes, body=body.strip()))

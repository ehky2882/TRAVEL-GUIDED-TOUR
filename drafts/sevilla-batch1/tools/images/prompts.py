GA = ("Answer with only YES or NO. Is this image a MODERN COLOUR PHOTOGRAPH? Answer NO if it is an engraving, etching, "
      "lithograph, drawing, painting, illustration, render, book or page scan, a historical black-and-white or sepia print, "
      "an antique photograph, a map, a plan, a postcard, a museum catalogue reproduction, a collage, or if it carries a large "
      "text overlay or watermark.")
def GB(desc, alike):
    return ("Answer with only YES or NO. Is this photograph clearly and specifically of " + desc + "? The photo must show that "
            "exact place as its main subject, and you must be able to positively recognise it as that place. Answer NO if it is "
            "instead: " + alike + "; or a general view of the surrounding city, street or neighbourhood; or food or drink; or a "
            "person or detail where the place itself cannot be identified; or a place you cannot positively identify as this one.")

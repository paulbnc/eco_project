from data.defaults import BATES_DEFAULTS

def parse_float(value):
    if value in (None, "", " "):
        return None
    return float(value)


def resolve_bates_parameters(form_data, ticker=None):
    """
    form_data : dict-like (request.form)
    ticker    : str ou None

    Retourne :
        - params : dict des paramètres finaux
        - source : dict indiquant l'origine de chaque paramètre
    """

    params = {}
    source = {}

    for key, default_value in BATES_DEFAULTS.items():
        user_value = parse_float(form_data.get(key))

        if user_value is not None:
            params[key] = user_value
            source[key] = "user"

        elif ticker:
            params[key] = None  # sera rempli par l'API plus tard
            source[key] = "api"

        else:
            params[key] = default_value
            source[key] = "default"

    return params, source

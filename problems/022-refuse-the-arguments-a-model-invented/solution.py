def checked_call(registry, name, arguments, schema):
    """Validate arguments against the schema, then call. Returns (ok, value)."""
    if not isinstance(arguments, dict):
        return False, "Arguments must be an object"
    properties = schema.get("properties",{})
    required = schema.get("required",{})
    for key in required:
        if key not in arguments:
            return False, f"missing required argument '{key}'"
    for key in arguments:
        if key not in properties:
            return False, f"Unknown Argument '{key}'"
    for key, value in arguments.items():
        expected = properties[key].get("type")
        if expected == "number":
            ok = isinstance(value, (int, float)) and not isinstance(value, bool)
        elif expected == "string":
            ok = isinstance(value, str)
        elif expected == "boolean":
            ok = isinstance(value, bool)
        else:
            ok = True
        if not ok:
            return False, f"argument '{key}' must be {expected}"
    try:
        result = registry.call(name, arguments)
    except ToolError as e:
        return False, str(e)
    except Exception as e:
        return False, f"tool '{name}' failed: {e}"
    return True, result if isinstance(result, str) else str(result)

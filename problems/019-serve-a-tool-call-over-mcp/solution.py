def call_tool(request):
    """Handle an MCP tools/call request."""
    request_id = request.get("id")
    params = request.get("params", {})
    name = params.get("name")
    if name not in HANDLERS:
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32602,
                "message": "Invalid params",
            },
        }
    arguments = params.get("arguments",{})
    try:
        value = HANDLERS[name](**arguments)
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "content": [
                    {"type": "text", "text": str(value)}
                ]
            },
        }
    except Exception as exc:
        return {
            "jsonrpc":"2.0",
            "id":request_id,
            "result":{
                "content":[
                    {
                        "type":"text",
                        "text":f"{type(exc).__name__}:{exc}",
                    }
                ],
                "isError":True,
            }
        }

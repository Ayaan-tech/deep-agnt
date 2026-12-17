def serve(messages):
    """Return responses for requests, and nothing for notifications."""
    responses = []
    for message in messages:
        if "id" not in message:
            continue

        method = message.get("method")
        if method == "ping":
            responses.append({"jsonrpc": "2.0", "id": message["id"], "result": {}})
       
        else:
            responses.append({
                "jsonrpc": "2.0",
                "id": message["id"],
                "error": {"code": -32601, "message": "Method not found"},
            })
    return responses

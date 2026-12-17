from agents import Agent, Runner, function_tool


def build_agent():
    @function_tool
    def search_orders(customer_id:str) ->str :
        return ORDERS.get(customer_id, "No order found for that customer")
    @function_tool
    def get_customer(customer_id: str) -> str:
        return CUSTOMERS.get(customer_id, "Customer not found")
    return Agent(
        name="Customer Support",
        instructions=(
            "Help customers with questions about their orders. "
            "Use search_orders to look up order details instead of guessing. "
            "Use get_customer when you need to verify a customer's name. "
            "If the customer ID is missing, ask for it."
        ),
        tools=[search_orders, get_customer],
        output_type=SupportAnswer,
        model=MODEL,
        model_settings=SETTINGS,
    )


async def answer(question):
    """Run the agent and return the SupportAnswer."""
    result = await Runner.run(
        build_agent(),
        question,
        max_turns=5
    )
    return result.final_output
    

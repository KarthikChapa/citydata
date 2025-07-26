"""
Google Cloud Function entry point for the Traffic Management Agent.
This function is triggered by a message on a Pub/Sub topic.
"""

import json
import logging
import functions_framework
from agent import traffic_agent

# Configure logging
logging.basicConfig(level=logging.INFO)

@functions_framework.http
def traffic_management_agent(request):
    """
    HTTP-triggered Cloud Function for local testing.
    
    Args:
        request (flask.Request): The request object.
    """
    try:
        # For local testing, we expect a raw JSON payload.
        # When deployed, this function would be triggered by Pub/Sub,
        # and the payload structure would be different.
        if request.is_json:
            message_data = request.get_data(as_text=True)
        else:
            return "Request must be JSON.", 400

        logging.info(f"Received raw message: {message_data}")

        # Hand off the message to the agent for processing
        traffic_agent.process(message_data)

        logging.info("Function execution completed successfully.")
        return "OK", 200

    except Exception as e:
        logging.error(f"An unexpected error occurred in the function: {e}", exc_info=True)
        return "Error", 500
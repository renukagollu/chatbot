"""
Simple rule-based chatbot service.

Contains core chatbot logic.
"""


class ChatbotService:
    """
    Basic chatbot implementation using rule-based responses.
    """

    def get_response(self, message: str) -> str:
        """
        Generate chatbot response.

        Args:
            message: User input message.

        Returns:
            Bot reply string.
        """
        message = message.lower()

        if "hello" in message:
            return "Hi there! How can I help you today?"

        if "how are you" in message:
            return "I'm just code, but I'm running perfectly!"

        if "bye" in message:
            return "Goodbye! Have a great day."

        return "I'm not sure how to respond to that yet."
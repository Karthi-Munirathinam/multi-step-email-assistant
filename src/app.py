import argparse

from src.logger import get_logger
from src.utils.typing import EmailInput
from src.pipelines.email_assistant import email_pipeline

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Multi-step Email Assistant")
    parser.add_argument("--subject", type=str, required=True, help="Email subject")
    parser.add_argument("--recipient", type=str, help="Recipient")
    parser.add_argument("--email_input", type=str, required=True, help="Email input")
    parser.add_argument("--tone", type=str, default="formal", help="Tone of the email")
    parser.add_argument("--word_limit", type=int, default=150, help="Word limit")

    args = parser.parse_args()

    input_data = EmailInput(
        subject=args.subject,
        recipient=args.recipient,
        tone=args.tone,
        word_limit=args.word_limit,
        email_input=args.email_input
    )

    logger.info("Running email assistant pipeline...")
    result = email_pipeline(input_data)
    print(result.model_dump_json(indent=2))

if __name__ == "__main__":
    main()

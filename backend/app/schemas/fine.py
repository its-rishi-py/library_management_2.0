from pydantic import BaseModel


class FinePayment(BaseModel):

    amount: int
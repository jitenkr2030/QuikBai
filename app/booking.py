from fastapi import APIRouter
from app.pdf import generate_invoice

router = APIRouter()

@router.post("/book/{maid_id}")
def book_maid(maid_id: int):
    invoice = generate_invoice(1, maid_id)
    return {
        "message": "Booking successful",
        "invoice": invoice
    }

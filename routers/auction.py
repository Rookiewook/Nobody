from fastapi import APIRouter

router = APIRouter()

@router.get("/auction")
def read_auction():
    return {"message": "Auction endpoint working"}

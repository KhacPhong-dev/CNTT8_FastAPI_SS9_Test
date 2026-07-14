from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field



app= FastAPI()
class Ticket(BaseModel):
    movie_name: str
    room_code: str
    quantity: int = Field(gt=0)
    status: str = "confirmed"

    

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed"}
]
@app.get("/tickets")
def get_tickets():
    return tickets_db

@app.post("/tickets")
def post_ticket(ticket: Ticket ):
    id=tickets_db[-1]["id"] + 1
    for ticket in tickets_db:
        if ticket['movie_name']==ticket.movie_name and ticket['room_code']==ticket.room_code:
            raise HTTPException(
                status_code=400,
                detail="Vé đã tồn tại"
            )
    tickets_db.append({
        "id": id,
        "movie_name": ticket.movie_name,
        "room_code": ticket.room_code,
        "quantity": ticket.quantity,
        "status": ticket.status
    })
    return {
    "message": "Đặt vé thành công",
    "ticket": tickets_db[-1]
    }
    
@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id:int):
    for ticket in tickets_db:
        if ticket['id']==ticket_id:
            tickets_db.remove(ticket)
            return {
                "message":"hủy vé thành công",
                "ticket": tickets_db
            }
        else:
            raise HTTPException(
            status_code=404,
            detail="Không tìm thấy vé"
        )
           
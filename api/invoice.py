# file: app/main.py
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import List
from fpdf import FPDF
from datetime import date
from fastapi import APIRouter
import uuid

router = APIRouter(prefix="/invoice", tags=["Invoice"])


class InvoiceItem(BaseModel):
    description: str
    cost: float = Field(..., ge=0)  # ensure cost is non-negative


class Invoice(BaseModel):
    invoice_id: uuid  # FIX: this is not working. lol
    date_issued: date = Field(
        default_factory=date.today
    )  # defaults to today if not provided
    due_date: date
    payee: str
    payer: str
    items: List[InvoiceItem]


@router.post("/new")
async def generate_receipt(invoice: Invoice):
    """
    Takes a JSON containing the following information:

    - date_issued (optional, defaults to today)
    - due_date
    - payee
    - payer
    - items: list of objects [{"description": str, "cost": float}]
    """

    pdf_file = f"receipt_{invoice.invoice_id}.pdf"

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Receipt", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Invoice ID: {invoice.invoice_id}", ln=True)
    pdf.cell(0, 10, f"Date Issued: {invoice.date_issued}", ln=True)
    pdf.cell(0, 10, f"Due Date: {invoice.due_date}", ln=True)
    pdf.cell(0, 10, f"Payee: {invoice.payee}", ln=True)
    pdf.cell(0, 10, f"Payer: {invoice.payer}", ln=True)
    pdf.ln(10)

    # Table header
    pdf.set_font("Arial", "B", 12)
    pdf.cell(80, 10, "Item", border=1)
    pdf.cell(30, 10, "Qty", border=1)
    pdf.cell(40, 10, "Unit Price", border=1)
    pdf.cell(40, 10, "Total", border=1)
    pdf.ln()

    # Table content
    pdf.set_font("Arial", "", 12)
    total_amount = 0
    for item in invoice.items:
        item_total = item.quantity * item.unit_price
        total_amount += item_total
        pdf.cell(80, 10, item.description, border=1)
        pdf.cell(30, 10, str(item.quantity), border=1)
        pdf.cell(40, 10, f"${item.unit_price:.2f}", border=1)
        pdf.cell(40, 10, f"${item_total:.2f}", border=1)
        pdf.ln()

    pdf.ln(5)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, f"Total Amount: ${total_amount:.2f}", ln=True, align="R")

    pdf.output(pdf_file)

    # TODO: now need to insert into database file, and request

    return FileResponse(pdf_file, media_type="application/pdf", filename=pdf_file)

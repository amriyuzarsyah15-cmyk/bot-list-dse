# BOT LIST ANGGOTA v1 - TANPA TSEL - KHUSUS MENGERJAKAN LIST ANGGOTA - TOKEN BEDA DARI BOT UTAMA - JANGAN PAKE TOKEN BOT MENU
import os, re, csv
from datetime import datetime, timezone, timedelta
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TOKEN_LIST") or os.getenv("TOKEN") or ""
NL = chr(10)
DIV = "━━━━━━━━━━━━━━━━"
FILE_LIST = "lists.csv"

# Format list: NOMOR SPASI 4 ICCID TERAKHIR - nomor boleh disensor pake * kayak 0857******* 6479
POLA_LIST = re.compile(r"^08[0-9*]{7,11}\s+\d{4}$")

PROVIDER = {
    "ISAT": {"0814", "0815", "0816", "0855", "0856", "0857", "0858"},
    "XL": {"0817", "0818", "0819", "0859", "0877", "0878"},
    "AXIS": {"0831", "0832", "0833", "0838"},
    "SF": {"0881", "0882", "0887", "0888", "0889"},
}

def cek_provider(nomor):
    awalan = nomor[:4]
    for nama, daftar in PROVIDER.items():
        if awalan in daftar:
            return nama
    return None

def jam_wib():
    return (datetime.now(timezone.utc) + timedelta(hours=7)).strftime("%Y-%m-%d %H:%M:%S")

def simpan_list(user_id, username, nomor, iccid4, provider):
    baru = not os.path

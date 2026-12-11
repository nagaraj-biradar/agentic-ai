from tools.cities import  get_available_cities
from tools.date_time import  get_current_datetime
from tools.emails import  send_email
from tools.forecast import  get_weather_for_city_and_date
from tools.invite import  draft_invite_message
from tools.news import get_top_news
from tools.remember import  remember
from tools.slots import (book_slot,get_all_slots,is_slot_available)
from .stocks import  get_stock_price
from .weather import  get_weather

## schemas of all the tools we have, so these get registered with the LLM
# and it knows what they do and how to call them

lc_tools = [get_weather, get_stock_price, get_top_news, get_all_slots, get_available_cities, get_current_datetime, get_weather_for_city_and_date, remember, send_email, draft_invite_message, book_slot, is_slot_available]

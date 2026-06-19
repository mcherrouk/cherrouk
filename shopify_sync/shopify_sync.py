from shopify_API import get_orders
from report import create_report
from Google_sheets import send_to_sheet
from Slack_notify import send_message
def main():
    orders = get_orders()
    report = create_report(orders)
    send_to_sheet(report)
    send_message("Sync terminée")
    if __name__=="__main__":main()

password = ""

while not password == '12345':
    password = input('enter password:')
    print("access denied")
print("access granted")

def cash_memo(invoice_no, date, cashier, customer):
    print("\n--- Cash Memo ---")
    print(f"{'Invoice No':<10}: {invoice_no}")
    print(f"{'Bill Date':<10}: {date}")
    print(f"{'Cashier':<10}: {cashier}")
    print(f"{'Customer':<10}: {customer}")
    print("-----------------\n")

while True:
    a = input("Enter invoice no (or type 'stop' to end): ")
    if a.lower() == 'stop':
        print("Closing cash memo system.")
        break
    
    b = input("Enter date of sell: ")
    c = input("Cashier: ")
    d = input("Customer name: ")

    cash_memo(a, b, c, d)

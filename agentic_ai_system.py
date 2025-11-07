
from customer_data import customers
import random
from fpdf import FPDF, HTMLMixin



class SalesAgent:
    def offer_loan(self, customer):
        offers = [
            {"amount": 200000, "rate": 12.5, "tenure": 24},
            {"amount": 300000, "rate": 11.0, "tenure": 36},
            {"amount": 400000, "rate": 10.5, "tenure": 48}
        ]
        print(f"\n SalesAgent: Hi {customer['name']}! Based on your profile, here are some loan offers:")
        for o in offers:
            print(f" - ₹{o['amount']} @ {o['rate']}% for {o['tenure']} months")
        return random.choice(offers)


class VerificationAgent:
    def verify_customer(self, customer):
        print(f"\n VerificationAgent: Verifying {customer['name']}’s details...")
        print(f" Phone verified: {customer['phone']}")
        print(f" Email verified: {customer['email']}")
        return True


class UnderwritingAgent:
    def evaluate_loan(self, customer, offer):
        print(f"\n💼 UnderwritingAgent: Evaluating eligibility...")
        score = customer['credit_score']
        salary = customer['salary']
        limit = customer['preapproved_limit']
        amount = offer['amount']

        if score < 700:
            decision = "Rejected"
            reason = "Low credit score"
        elif amount <= limit:
            decision = "Approved"
            reason = "Within pre-approved limit"
        elif amount <= 2 * limit and (salary * 0.5) >= (amount / offer['tenure']):
            decision = "Approved with salary slip verification"
            reason = "EMI within 50% of salary"
        else:
            decision = "Rejected"
            reason = "Amount exceeds eligibility"

        print(f"Decision: {decision} ({reason})")
        return decision, reason


class SanctionLetterAgent:
    def generate_letter(self, customer, offer, decision):
        print(f"\n📄 SanctionLetterAgent: Generating sanction letter...")
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, txt="TATA CAPITAL - PERSONAL LOAN SANCTION LETTER", ln=True, align='C')
        pdf.cell(200, 10, txt=f"Name: {customer['name']}", ln=True)
        pdf.cell(200, 10, txt=f"Loan Amount: Rs. {offer['amount']}", ln=True)  # ✅ changed ₹ to Rs.
        pdf.cell(200, 10, txt=f"Tenure: {offer['tenure']} months", ln=True)
        pdf.cell(200, 10, txt=f"Interest Rate: {offer['rate']}%", ln=True)
        pdf.cell(200, 10, txt=f"Status: {decision}", ln=True)
        pdf.output("sanction_letter.pdf")
        print("✅ Letter saved as 'sanction_letter.pdf'")


class MasterAgent:
    def __init__(self):
        self.sales_agent = SalesAgent()
        self.verify_agent = VerificationAgent()
        self.underwriting_agent = UnderwritingAgent()
        self.sanction_agent = SanctionLetterAgent()

    def start_conversation(self, name):
        
        customer = next((c for c in customers if c["name"].lower() == name.lower()), None)
        if not customer:
            print(" Customer not found in database.")
            return

        print(f"\n MasterAgent: Hello {customer['name']} from {customer['city']}!")
        print("Welcome to Tata Capital’s AI Loan Assistant 💰")

    
        offer = self.sales_agent.offer_loan(customer)


        verified = self.verify_agent.verify_customer(customer)
        if not verified:
            print(" Verification failed. Ending session.")
            return

        decision, reason = self.underwriting_agent.evaluate_loan(customer, offer)

        self.sanction_agent.generate_letter(customer, offer, decision)

        print(f"\n🤖 MasterAgent: {decision}! Reason: {reason}")
        print("Thank you for choosing Tata Capital 🙏")

if __name__ == "__main__":
    master = MasterAgent()
    user_name = input("Enter customer name: ")
    master.start_conversation(user_name)

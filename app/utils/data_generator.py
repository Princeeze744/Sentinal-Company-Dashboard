import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_customer_data(n_records=500):
    """Generate sample customer data for testing"""
    
    np.random.seed(42)
    
    # Customer names
    first_names = ['John', 'Sarah', 'Mike', 'Emily', 'David', 'Lisa', 'James', 'Emma', 'Robert', 'Anna',
                   'William', 'Sophia', 'Richard', 'Olivia', 'Joseph', 'Ava', 'Thomas', 'Mia', 'Charles', 'Isabella']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
                  'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin']
    
    data = []
    
    for i in range(n_records):
        # Basic info
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        customer_id = f"CUST-{1000 + i}"
        
        # Engagement metrics
        days_since_last_purchase = np.random.exponential(30)
        total_purchases = np.random.poisson(10)
        avg_order_value = np.random.normal(150, 50)
        
        # Email engagement
        emails_opened_last_month = np.random.poisson(5)
        emails_sent_last_month = np.random.randint(4, 12)
        email_open_rate = emails_opened_last_month / max(emails_sent_last_month, 1)
        
        # Website activity
        website_visits_last_month = np.random.poisson(8)
        pages_per_visit = np.random.normal(4, 2)
        
        # Support interactions
        support_tickets_last_90_days = np.random.poisson(1)
        complaints_last_90_days = np.random.poisson(0.3)
        
        # Account info
        account_age_months = np.random.randint(1, 60)
        subscription_type = random.choice(['Free', 'Basic', 'Premium', 'Enterprise'])
        
        # Calculate churn probability based on risk factors
        churn_score = 0
        churn_score += min(days_since_last_purchase / 10, 5)  # Inactive = higher risk
        churn_score += max(0, 3 - total_purchases)  # Few purchases = higher risk
        churn_score += max(0, 0.5 - email_open_rate) * 5  # Low engagement = higher risk
        churn_score += complaints_last_90_days * 2  # Complaints = higher risk
        churn_score += max(0, 3 - website_visits_last_month) * 0.5  # Low visits = higher risk
        
        # Add some randomness
        churn_score += np.random.normal(0, 1)
        
        # Convert to binary churn (1 = churned, 0 = retained)
        churn_probability = 1 / (1 + np.exp(-churn_score + 5))
        churned = 1 if np.random.random() < churn_probability else 0
        
        data.append({
            'customer_id': customer_id,
            'name': name,
            'days_since_last_purchase': round(days_since_last_purchase, 0),
            'total_purchases': total_purchases,
            'avg_order_value': round(max(avg_order_value, 20), 2),
            'emails_opened_last_month': emails_opened_last_month,
            'email_open_rate': round(min(email_open_rate, 1), 2),
            'website_visits_last_month': website_visits_last_month,
            'pages_per_visit': round(max(pages_per_visit, 1), 1),
            'support_tickets_last_90_days': support_tickets_last_90_days,
            'complaints_last_90_days': complaints_last_90_days,
            'account_age_months': account_age_months,
            'subscription_type': subscription_type,
            'churned': churned
        })
    
    return pd.DataFrame(data)


def generate_employee_data(n_records=200):
    """Generate sample employee data for testing"""
    
    np.random.seed(42)
    
    first_names = ['John', 'Sarah', 'Mike', 'Emily', 'David', 'Lisa', 'James', 'Emma', 'Robert', 'Anna',
                   'William', 'Sophia', 'Richard', 'Olivia', 'Joseph', 'Ava', 'Thomas', 'Mia', 'Charles', 'Isabella']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
    
    departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations', 'Product', 'Customer Success']
    
    data = []
    
    for i in range(n_records):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        employee_id = f"EMP-{1000 + i}"
        
        # Work patterns
        avg_hours_per_week = np.random.normal(42, 8)
        late_nights_last_month = np.random.poisson(3)
        weekend_work_days_last_month = np.random.poisson(1)
        
        # Time off
        sick_days_last_90_days = np.random.poisson(1)
        vacation_days_taken_ytd = np.random.randint(0, 15)
        vacation_days_available = np.random.randint(5, 20)
        
        # Performance
        tasks_completed_last_month = np.random.poisson(25)
        tasks_assigned_last_month = np.random.poisson(28)
        completion_rate = tasks_completed_last_month / max(tasks_assigned_last_month, 1)
        
        # Meetings
        meetings_attended_last_month = np.random.poisson(15)
        meetings_missed_last_month = np.random.poisson(1)
        one_on_ones_last_month = np.random.randint(0, 4)
        
        # Engagement
        slack_messages_per_day = np.random.poisson(20)
        collaboration_score = np.random.normal(70, 15)
        
        # Tenure
        tenure_months = np.random.randint(1, 72)
        department = random.choice(departments)
        
        # Calculate burnout probability
        burnout_score = 0
        burnout_score += max(0, avg_hours_per_week - 40) * 0.3  # Overwork
        burnout_score += late_nights_last_month * 0.5  # Late nights
        burnout_score += weekend_work_days_last_month * 1  # Weekend work
        burnout_score += meetings_missed_last_month * 1.5  # Missing meetings
        burnout_score += max(0, 1 - completion_rate) * 5  # Falling behind
        burnout_score += sick_days_last_90_days * 0.5  # Health issues
        burnout_score -= one_on_ones_last_month * 0.5  # Support helps
        burnout_score -= min(vacation_days_taken_ytd / 5, 2)  # Taking breaks helps
        
        burnout_score += np.random.normal(0, 1)
        
        burnout_probability = 1 / (1 + np.exp(-burnout_score + 4))
        burned_out = 1 if np.random.random() < burnout_probability else 0
        
        data.append({
            'employee_id': employee_id,
            'name': name,
            'department': department,
            'tenure_months': tenure_months,
            'avg_hours_per_week': round(avg_hours_per_week, 1),
            'late_nights_last_month': late_nights_last_month,
            'weekend_work_days_last_month': weekend_work_days_last_month,
            'sick_days_last_90_days': sick_days_last_90_days,
            'vacation_days_taken_ytd': vacation_days_taken_ytd,
            'vacation_days_available': vacation_days_available,
            'tasks_completed_last_month': tasks_completed_last_month,
            'completion_rate': round(min(completion_rate, 1), 2),
            'meetings_attended_last_month': meetings_attended_last_month,
            'meetings_missed_last_month': meetings_missed_last_month,
            'one_on_ones_last_month': one_on_ones_last_month,
            'slack_messages_per_day': slack_messages_per_day,
            'collaboration_score': round(max(min(collaboration_score, 100), 0), 1),
            'burned_out': burned_out
        })
    
    return pd.DataFrame(data)


def save_sample_data():
    """Generate and save sample datasets"""
    
    customer_df = generate_customer_data(500)
    employee_df = generate_employee_data(200)
    
    customer_df.to_csv('data/sample_customers.csv', index=False)
    employee_df.to_csv('data/sample_employees.csv', index=False)
    
    print("✅ Sample data generated!")
    print(f"   - data/sample_customers.csv ({len(customer_df)} records)")
    print(f"   - data/sample_employees.csv ({len(employee_df)} records)")
    
    return customer_df, employee_df


if __name__ == "__main__":
    save_sample_data()
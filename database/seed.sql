-- SupportMind AI Seed Data
-- PostgreSQL-compatible

-- Insert default admin user
INSERT INTO users (email, username, full_name, hashed_password, role, is_active)
VALUES (
    'admin@supportmind.com',
    'admin',
    'Admin User',
    '$2b$12$LQv3c1YhRycG0W8KkSnyouOJZ4VwF7.Ee8J6y8Tlg.gQ8PJq8S.O2', -- password: admin123
    'admin',
    TRUE
);

-- Insert default customer user
INSERT INTO users (email, username, full_name, hashed_password, role, is_active)
VALUES (
    'customer@supportmind.com',
    'customer1',
    'Test Customer',
    '$2b$12$LQv3c1YhRycG0W8KkSnyouOJZ4VwF7.Ee8J6y8Tlg.gQ8PJq8S.O2', -- password: customer123
    'agent',
    TRUE
);

-- Insert sample customers
INSERT INTO customers (user_id, email, phone, company, name)
VALUES (1, 'acme@example.com', '+1-555-0100', 'Acme Corp', 'Acme Corp');

INSERT INTO customers (user_id, email, phone, company, name)
VALUES (1, 'stark@example.com', '+1-555-0101', 'Stark Industries', 'Tony Stark');

INSERT INTO customers (user_id, email, phone, company, name)
VALUES (1, 'wayne@example.com', '+1-555-0102', 'Wayne Enterprises', 'Bruce Wayne');

-- Insert sample conversations
INSERT INTO conversations (customer_id, title)
VALUES (1, 'Acme Support - Initial Contact');

INSERT INTO conversations (customer_id, title)
VALUES (2, 'Stark Industries - System Issue');

INSERT INTO conversations (customer_id, title)
VALUES (3, 'Wayne Enterprises - Billing');

-- Insert sample messages
INSERT INTO messages (conversation_id, sender, content, role)
VALUES (1, 'user', 'Hello, I need help with my recent order', 'user');

INSERT INTO messages (conversation_id, sender, content, role)
VALUES (1, 'agent', 'Hello! I''d be happy to help you with your order. Could you please provide your order number?', 'assistant');

INSERT INTO messages (conversation_id, sender, content, role)
VALUES (2, 'user', 'My system is showing an error 500 when I try to access the dashboard', 'user');

INSERT INTO messages (conversation_id, sender, content, role)
VALUES (2, 'agent', 'I understand you''re getting a 500 error. Let me check your account history and see what might be causing this.', 'assistant');

-- Insert sample tickets
INSERT INTO tickets (customer_id, agent_id, issue, description, priority, status)
VALUES (1, NULL, 'Order delay', 'Customer reporting order #12345 is delayed by 2 weeks', 'high', 'open');

INSERT INTO tickets (customer_id, agent_id, issue, description, priority, status)
VALUES (2, NULL, 'System error 500', 'Dashboard returning 500 error on login', 'urgent', 'in_progress');

INSERT INTO tickets (customer_id, agent_id, issue, description, priority, status)
VALUES (3, NULL, 'Billing discrepancy', 'Invoice #5678 shows $500 charge that shouldn''t be there', 'medium', 'open');

-- Insert sample resolutions
INSERT INTO resolutions (ticket_id, solution, success, resolution_type)
VALUES (1, 'Provided updated shipping estimate and expedited replacement', 1, 'agent');

INSERT INTO resolutions (ticket_id, solution, success, resolution_type)
VALUES (2, 'Reset API credentials and cleared cache', 1, 'agent');

INSERT INTO resolutions (ticket_id, solution, success, resolution_type)
VALUES (3, 'Issued refund for incorrect charge', 1, 'agent');

-- Insert sample knowledge base entries
INSERT INTO knowledge_base (title, content, category, is_public)
VALUES ('Common Login Issues', 'Users experiencing login problems should: 1) Clear browser cache, 2) Reset password, 3) Check credentials', 'auth', 1);

INSERT INTO knowledge_base (title, content, category, is_public)
VALUES ('Troubleshooting 500 Errors', '500 errors are typically caused by: 1) Server overload, 2) Database connection issues, 3) Code errors. Check logs for specifics.', 'errors', 1);

INSERT INTO knowledge_base (title, content, category, is_public)
VALUES ('Billing Best Practices', 'Always verify invoice numbers against purchase orders. Flag discrepancies over $100 for review.', 'billing', 1);

-- Sample memory entries (Hindsight-style)
-- These would normally come from the Hindsight API, but we''re seeding for development
INSERT INTO messages (conversation_id, sender, content, role, memory_tags)
VALUES (1, 'user', 'I have a corporate account with Net-30 terms', 'user', '["preference", "account_type"]');

INSERT INTO messages (conversation_id, sender, content, role, memory_tags)
VALUES (2, 'user', 'This is the third time I''ve contacted about this error', 'user', '["recurring_issue", "frustration_level"]');

INSERT INTO messages (conversation_id, sender, content, role, memory_tags)
VALUES (3, 'user', 'I prefer email communication over phone calls', 'user', '["preference", "communication_style"]');

-- Update timestamps for recently created items
UPDATE tickets SET updated_at = CURRENT_TIMESTAMP WHERE id IN (1, 2, 3);
UPDATE conversations SET updated_at = CURRENT_TIMESTAMP WHERE id IN (1, 2, 3);

SELECT 'Seed data inserted successfully!' AS message;
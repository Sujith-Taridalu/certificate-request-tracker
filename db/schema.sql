CREATE TABLE IF NOT EXISTS certificate_requests (
    id SERIAL PRIMARY KEY,
    domain VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL
);

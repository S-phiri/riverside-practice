-- 300 obviously fake members (no real personal data anywhere).
INSERT INTO members (full_name, email, phone, date_of_birth, home_address, id_number, joined_at)
SELECT
    'Test Member ' || g,
    'member' || g || '@example.test',
    '+27 71 000 ' || lpad(g::text, 4, '0'),
    DATE '1960-01-01' + (g * 37 % 15000),
    g || ' Fake Street, Riverside',
    'FAKE-' || lpad(g::text, 9, '0'),
    NOW() - (g || ' days')::interval
FROM generate_series(1, 300) AS g;

INSERT INTO tools (name, description) VALUES
    ('Cordless drill',     '18V drill with two batteries'),
    ('Ladder (3m)',        'Aluminium step ladder'),
    ('Pressure washer',    'Electric, 130 bar'),
    ('Hedge trimmer',      'Petrol, 60cm blade'),
    ('Circular saw',       '185mm blade, guide included'),
    ('Tile cutter',        'Manual, up to 600mm tiles'),
    ('Wheelbarrow',        '90 litre, pneumatic tyre'),
    ('Sander',             'Random orbital, 125mm'),
    ('Spirit level',       '1.2m, three vials'),
    ('Socket set',         '94 pieces, metric'),
    ('Lawn mower',         'Electric, 38cm cut'),
    ('Carpet cleaner',     'Upright, with upholstery tool');

-- Two tools currently out (returned_at IS NULL), one returned in the past.
INSERT INTO loans (tool_id, member_id, borrowed_at, returned_at) VALUES
    (1, 5,  NOW() - INTERVAL '3 days',  NULL),
    (2, 17, NOW() - INTERVAL '20 days', NULL),
    (3, 42, NOW() - INTERVAL '40 days', NOW() - INTERVAL '30 days');

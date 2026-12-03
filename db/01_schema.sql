-- Column order matters: member.html reads member[6] as id_number.
CREATE TABLE members (
    id            SERIAL PRIMARY KEY,
    full_name     TEXT NOT NULL,
    email         TEXT NOT NULL,
    phone         TEXT,
    date_of_birth DATE,
    home_address  TEXT,
    id_number     TEXT,
    joined_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE tools (
    id          SERIAL PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT
);

CREATE TABLE loans (
    id          SERIAL PRIMARY KEY,
    tool_id     INTEGER NOT NULL REFERENCES tools(id),
    member_id   INTEGER NOT NULL REFERENCES members(id),
    borrowed_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    returned_at TIMESTAMPTZ
);

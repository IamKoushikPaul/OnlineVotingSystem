-- ============================================
-- ONLINE VOTING SYSTEM DATABASE
-- ============================================

-- 1. CONSTITUENCIES TABLE
CREATE TABLE Constituencies (
    constituency_id NUMBER PRIMARY KEY,
    constituency_name VARCHAR2(100) NOT NULL,
    constituency_district VARCHAR2(100) NOT NULL
);

-- ============================================

-- 2. PARTIES TABLE
CREATE TABLE Parties (
    party_id NUMBER PRIMARY KEY,
    party_name VARCHAR2(100) UNIQUE NOT NULL,
    party_symbol VARCHAR2(50)
);

-- ============================================

-- 3. VOTERS TABLE
CREATE TABLE Voters (
    voter_id NUMBER PRIMARY KEY,
    voter_nid_number VARCHAR2(20) UNIQUE NOT NULL,
    voter_full_name VARCHAR2(100) NOT NULL,
    voter_age NUMBER CHECK (voter_age >= 18),
    voter_constituency_id NUMBER,
    voter_has_voted CHAR(1) DEFAULT 'N',

    FOREIGN KEY (voter_constituency_id)
        REFERENCES Constituencies(constituency_id)
);

-- ============================================

-- 4. CANDIDATES TABLE
CREATE TABLE Candidates (
    candidate_id NUMBER PRIMARY KEY,
    candidate_voter_id NUMBER UNIQUE,
    candidate_party_id NUMBER,
    candidate_constituency_id NUMBER,

    FOREIGN KEY (candidate_voter_id)
        REFERENCES Voters(voter_id),

    FOREIGN KEY (candidate_party_id)
        REFERENCES Parties(party_id),

    FOREIGN KEY (candidate_constituency_id)
        REFERENCES Constituencies(constituency_id)
);

-- ============================================

-- 5. VOTES TABLE
CREATE TABLE Votes (
    vote_id NUMBER PRIMARY KEY,
    vote_candidate_id NUMBER,
    vote_constituency_id NUMBER,
    vote_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (vote_candidate_id)
        REFERENCES Candidates(candidate_id),

    FOREIGN KEY (vote_constituency_id)
        REFERENCES Constituencies(constituency_id)
);

-- ============================================

-- 6. ELECTION RESULT TABLE
CREATE TABLE Election_Result (
    result_id NUMBER PRIMARY KEY,
    constituency_id NUMBER,
    winner_candidate_id NUMBER,
    total_votes NUMBER,

    FOREIGN KEY (constituency_id)
        REFERENCES Constituencies(constituency_id),

    FOREIGN KEY (winner_candidate_id)
        REFERENCES Candidates(candidate_id)
);
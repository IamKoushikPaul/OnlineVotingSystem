import mysql.connector 


def connectDB():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="voting_db"
    )
# Add Constituency
def addConstituency(conn):
    cur = conn.cursor()
    id = int(input("ID: "))
    name = input("Name: ")
    district = input("District: ")

    cur.execute("INSERT INTO Constituencies VALUES (%s,%s,%s)", (id, name, district))
    conn.commit()
    print("Added!")
    

# Add Party
def addParty(conn):
    cur = conn.cursor()
    id = int(input("ID: "))
    name = input("Name: ")
    symbol = input("Symbol: ")

    cur.execute("INSERT INTO Parties VALUES (%s,%s,%s)", (id, name, symbol))
    conn.commit()
    print("Added!")

# Add Voter
def addVoter(conn):
    cur = conn.cursor()
    id = int(input("ID: "))
    nid = input("NID: ")
    name = input("Name: ")
    age = int(input("Age: "))
    cid = int(input("Constituency ID: "))

    cur.execute(
        "INSERT INTO Voters VALUES (%s,%s,%s,%s,%s,'N')",
        (id, nid, name, age, cid)
    )
    conn.commit()
    print("Added!")

# Add Candidate
def addCandidate(conn):
    cur = conn.cursor()
    id = int(input("Candidate ID: "))
    voter_id = int(input("Voter ID: "))
    party_id = int(input("Party ID: "))
    cid = int(input("Constituency ID: "))

    cur.execute(
        "INSERT INTO Candidates VALUES (%s,%s,%s,%s)",
        (id, voter_id, party_id, cid)
    )
    conn.commit()
    print("Added!")

# Cast Vote (IMPORTANT LOGIC)
def castVote(conn):
    cur = conn.cursor()

    voter_id = int(input("Enter your Voter ID: "))
    candidate_id = int(input("Enter Candidate ID: "))

    # Check if already voted
    cur.execute("SELECT voted_status FROM Voters WHERE voter_id=%s", (voter_id,))
    result = cur.fetchone()

    if not result:
        print("Voter not found!")
        return

    if result[0] == 'Y':
        print("You already voted!")
        return

    # Insert vote
    cur.execute(
        "INSERT INTO Votes (vote_candidate_id, vote_constituency_id) "
        "SELECT %s, constituency_id FROM Voters WHERE voter_id=%s",
        (candidate_id, voter_id)
    )

    # Update status
    cur.execute("UPDATE Voters SET voted_status='Y' WHERE voter_id=%s", (voter_id,))

    conn.commit()
    print("Vote Cast Successfully!")

# Show Results
def showResults(conn):
    cur = conn.cursor()

    query = """
    SELECT c.candidate_id, p.party_name, COUNT(v.vote_id) as total_votes
    FROM Candidates c
    JOIN Parties p ON c.party_id = p.party_id
    LEFT JOIN Votes v ON c.candidate_id = v.vote_candidate_id
    GROUP BY c.candidate_id
    ORDER BY total_votes DESC
    """

    cur.execute(query)

    print("\n=== RESULTS ===")
    for row in cur.fetchall():
        print(f"Candidate ID: {row[0]}, Party: {row[1]}, Votes: {row[2]}")

# Menu
def menu(conn):
    while True:
        print("\n===== VOTING SYSTEM =====")
        print("1. Add Constituency")
        print("2. Add Party")
        print("3. Add Voter")
        print("4. Add Candidate")
        print("5. Cast Vote")
        print("6. Show Results")
        print("0. Exit")

        choice = input("Choice: ")

        if choice == "1": addConstituency(conn)
        elif choice == "2": addParty(conn)
        elif choice == "3": addVoter(conn)
        elif choice == "4": addCandidate(conn)
        elif choice == "5": castVote(conn)
        elif choice == "6": showResults(conn)
        elif choice == "0":
            conn.close()
            break
        else:
            print("Invalid!")

# Main
if __name__ == "__main__":
    conn = connectDB()
    print("Connected to DB!")
    menu(conn)
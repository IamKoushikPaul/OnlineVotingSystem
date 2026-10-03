import mysql.connector


# DATABASE CONNECTION

def connectDB():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="voting_db"
    )



# ID GENERATOR FUNCTION

def generateID(prefix, table_name, column_name, conn):
    """
    Example:
    C001  = Constituency
    P001  = Party
    V001  = Voter
    CA001 = Candidate
    VT001 = Vote
    """
    cur = conn.cursor()

    query = f"SELECT {column_name} FROM {table_name} ORDER BY {column_name} DESC LIMIT 1"
    cur.execute(query)

    result = cur.fetchone()

    if result and result[0]:
        last_id = str(result[0])
        number = int(''.join(filter(str.isdigit, last_id))) + 1
    else:
        number = 1

    return f"{prefix}{number:03d}"



# ADD CONSTITUENCY

def addConstituency(conn):
    cur = conn.cursor()

    constituency_id = generateID("C", "Constituencies", "constituency_id", conn)
    name = input("Enter Constituency Name: ").strip()
    district = input("Enter District: ").strip()

    try:
        cur.execute(
            "INSERT INTO Constituencies VALUES (%s, %s, %s)",
            (constituency_id, name, district)
        )

        conn.commit()
        print(f"Constituency Added Successfully! ID: {constituency_id}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# ADD PARTY

def addParty(conn):
    cur = conn.cursor()

    party_id = generateID("P", "Parties", "party_id", conn)
    name = input("Enter Party Name: ").strip()
    symbol = input("Enter Party Symbol: ").strip()

    try:
        cur.execute(
            "INSERT INTO Parties VALUES (%s, %s, %s)",
            (party_id, name, symbol)
        )

        conn.commit()
        print(f"Party Added Successfully! ID: {party_id}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# ADD VOTER

def addVoter(conn):
    cur = conn.cursor()

    voter_id = generateID("V", "Voters", "voter_id", conn)
    nid = input("Enter NID: ").strip()
    name = input("Enter Voter Name: ").strip()

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Invalid Age!")
        return

    constituency_id = input("Enter Constituency ID (Example: C001): ").strip()

    try:
        cur.execute(
            "INSERT INTO Voters VALUES (%s, %s, %s, %s, %s, 'N')",
            (voter_id, nid, name, age, constituency_id)
        )

        conn.commit()
        print(f"Voter Added Successfully! ID: {voter_id}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# ADD CANDIDATE

def addCandidate(conn):
    cur = conn.cursor()

    candidate_id = generateID("CA", "Candidates", "candidate_id", conn)

    voter_id = input("Enter Voter ID (Example: V001): ").strip()
    party_id = input("Enter Party ID (Example: P001): ").strip()
    constituency_id = input("Enter Constituency ID (Example: C001): ").strip()

    if not voter_id or not party_id or not constituency_id:
        print("Invalid input! Please enter all required IDs.")
        return

    try:
        cur.execute(
            "INSERT INTO Candidates VALUES (%s, %s, %s, %s)",
            (candidate_id, voter_id, party_id, constituency_id)
        )

        conn.commit()
        print(f"Candidate Added Successfully! ID: {candidate_id}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# CAST VOTE

def castVote(conn):
    cur = conn.cursor()

    voter_id = input("Enter Your Voter ID: ").strip()
    candidate_id = input("Enter Candidate ID: ").strip()

    try:
        # Check voter
        cur.execute(
            "SELECT voted_status, constituency_id FROM Voters WHERE voter_id = %s",
            (voter_id,)
        )

        result = cur.fetchone()

        if not result:
            print("Voter Not Found!")
            return

        voted_status, constituency_id = result

        if voted_status == 'Y':
            print("You Have Already Voted!")
            return

        # Check candidate exists
        cur.execute(
            "SELECT * FROM Candidates WHERE candidate_id = %s",
            (candidate_id,)
        )

        if not cur.fetchone():
            print("Candidate Not Found!")
            return

        # Generate vote ID
        vote_id = generateID("VT", "Votes", "vote_id", conn)

        # Insert vote
        cur.execute(
            "INSERT INTO Votes VALUES (%s, %s, %s)",
            (vote_id, candidate_id, constituency_id)
        )

        # Update voter status
        cur.execute(
            "UPDATE Voters SET voted_status = 'Y' WHERE voter_id = %s",
            (voter_id,)
        )

        conn.commit()
        print(f"Vote Cast Successfully! Vote ID: {vote_id}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# SHOW RESULTS

def showResults(conn):
    cur = conn.cursor()

    query = """
    SELECT c.candidate_id, p.party_name, COUNT(v.vote_id) AS total_votes
    FROM Candidates c
    JOIN Parties p ON c.party_id = p.party_id
    LEFT JOIN Votes v ON c.candidate_id = v.vote_candidate_id
    GROUP BY c.candidate_id, p.party_name
    ORDER BY total_votes DESC
    """

    try:
        cur.execute(query)

        print("\n===== ELECTION RESULTS =====")

        results = cur.fetchall()

        if not results:
            print("No votes found.")
            return

        for row in results:
            print(f"Candidate ID: {row[0]}, Party: {row[1]}, Votes: {row[2]}")

    except mysql.connector.Error as err:
        print("Database Error:", err)



# MENU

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

        choice = input("Enter Choice: ").strip()

        if choice == "1":
            addConstituency(conn)

        elif choice == "2":
            addParty(conn)

        elif choice == "3":
            addVoter(conn)

        elif choice == "4":
            addCandidate(conn)

        elif choice == "5":
            castVote(conn)

        elif choice == "6":
            showResults(conn)

        elif choice == "0":
            conn.close()
            print("Exited Successfully!")
            break

        else:
            print("Invalid Choice! Please try again.")



# MAIN

if __name__ == "__main__":
    try:
        conn = connectDB()
        print("Connected to Database Successfully!")
        menu(conn)

    except mysql.connector.Error as err:
        print("Connection Error:", err)
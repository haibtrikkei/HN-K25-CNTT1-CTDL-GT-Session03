def tim_diem_cao(marks):
    lagest_mark = []
    
    max_mark = 0
    for m in marks:
        if(max_mark < m["mark"]):
            max_mark = m["mark"]

    for m in marks:
        if(m["mark"] == max_mark):
            lagest_mark.append(m["name"])

    return max_mark,lagest_mark

def main():
    list = [
        {"name": "An", "mark": 8},
        {"name": "Binh", "mark": 9},
        {"name": "Chi", "mark": 10},
        {"name": "Dung", "mark": 10},
        {"name": "Duc", "mark": 7},
        {"name": "Ngoc", "mark": 10},
    ]
    print(tim_diem_cao(list))

if __name__ == "__main__":
    main()
    def sample():
        return [
            {"code": "DH01", "buyer": "an", "amount": 300000},
            {"code": "DH02", "buyer": "binh", "amount": 1500000},
            {"code": "DH03", "buyer": "an", "amount": 200000},
            {"code": "DH04", "buyer": "chi", "amount": 250000},
            {"code": "DH05", "buyer": "binh", "amount": 100000},
            {"code": "DH06", "buyer": "dung", "amount": 1600000},
            {"code": "DH07", "buyer": "an", "amount": 150000},
        ]
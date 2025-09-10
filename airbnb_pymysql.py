import pymysql

connection = pymysql.connect(
    host='127.0.0.1',
    user='root',
    password='smoot1086',
    db='airbnb',
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

# 새로운 제품 추가
with connection.cursor() as cursor:
    sql = 'INSERT INTO Products(productName, price, stockQuantity) VALUES(%s, %s,%s)'
    cursor.execute(sql, ('Python Book', 29.99, 10))
    connection.commit()

    # 고객목록 조회
    cursor.execute('SELECT * FROM Products')
    for book in cursor.fetchall():
        print(book)

    #제품 재고 업데이트
    sql = 'UPDATE Products SET stockQuantity = stockQuantity - %s WHERE productID=%s'
    cursor.execute(sql, (1,1))
    connection.commit()

    # 고객별 총 주문 금액 계산
    sql = 'SELECT customerID, sum(totalAmount) AS total_Amount FROM orders GROUP BY customerID'
    cursor.execute(sql)
    datas = cursor.fetchall()
    print(datas)

    #고객 이메일 업데이트
    sql = 'UPDATE customers SET email = %s WHERE customerID = %s'
    cursor.execute(sql, ('update@update.com',1))
    connection.commit()

    # 주문취소
    sql = 'DELETE FROM orders WHERE orderID = %s'
    cursor.execute(sql, (15))
    connection.commit()

    # 특정 제품 검색
    sql = 'SELECT * FROM products WHERE productName LIKE %s'
    cursor.execute(sql, ('%Book%'))
    datas = cursor.fetchall()
    for data in datas:
        print(data['productName'])

    # 특정 고객의 모든 주문 조회
    sql = 'SELECT * FROM orders WHERE customerID = %s'
    cursor.execute(sql, (1))
    datas = cursor. fetchall()
    for data in datas:
        print(data)

    # 가장 많이 주문한 고객
    sql = '''SELECT customerID, COUNT(*) AS ordercount FROM orders 
            GROUP BY customerID ORDER BY ordercount DESC LIMIT 1'''
    cursor.execute(sql, )
    data = cursor.fetchone()
    print(data)

cursor.close()



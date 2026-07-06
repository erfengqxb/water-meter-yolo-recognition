from ..core import mysqlHelper
from ..entity import Users 
class UsersDao(object):
	def __init__(self):
		self.mysqlutil = mysqlHelper.MySqlHelper()


	def insert(self,datas):
		sql = "insert into users (UserName,PWD,UserType) value('" + str(datas.UserName) +"','" + str(datas.PWD) +"','" + str(datas.UserType) +"');"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def update(self,datas):
		sql = "UPDATE users SET UserName='"+str(datas.UserName)+"',PWD='"+str(datas.PWD)+"',UserType='"+str(datas.UserType)+"' WHERE Id="+str(datas.Id)+";"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def delete(self,id):
		sql = "DELETE FROM users WHERE Id="+str(id)+";"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def select_all(self):
		sql    = "select * from users";
		result =  self.mysqlutil.query(sql, "")
		lists  = []
		if result > 0:
			for row in self.mysqlutil.cursor.fetchall():
				usersdao_entity = Users.Users()
				usersdao_entity.Id = str(row[0])
				usersdao_entity.UserName = str(row[1])
				usersdao_entity.PWD = str(row[2])
				usersdao_entity.UserType = str(row[3])
				lists.append(usersdao_entity)
			self.mysqlutil.end()
		return lists

	def select_single(self,id):
		sql    = "select * from users where id = "+ str(id)+";"
		result =  self.mysqlutil.query(sql, "")
		usersdao_entity = None;
		if result > 0:
			usersdao_entity = Users.Users()
			for row in self.mysqlutil.cursor.fetchall():
				usersdao_entity.Id = str(row[0])
				usersdao_entity.UserName = str(row[1])
				usersdao_entity.PWD = str(row[2])
				usersdao_entity.UserType = str(row[3])
			self.mysqlutil.end()
		return usersdao_entity
	

	def check_login(self,UserName,PWD,UserType):
		sql    = "select * from users where UserName='"+ str(UserName)+"' and PWD='"+PWD+"' and UserType='"+UserType+"';"
		result =  self.mysqlutil.query(sql, "")
		usersdao_entity = None;
		if result > 0:
			usersdao_entity = Users.Users()
			for row in self.mysqlutil.cursor.fetchall():
				usersdao_entity.Id = str(row[0])
				usersdao_entity.UserName = str(row[1])
				usersdao_entity.PWD = str(row[2])
				usersdao_entity.UserType = str(row[3])
			self.mysqlutil.end()
		return usersdao_entity
	

	def check_exist(self,UserName,UserType):
		sql    = "select * from users where UserName='"+ str(UserName)+"' and UserType='"+UserType+"';"
		result =  self.mysqlutil.query(sql, "")
		usersdao_entity = None;
		if result > 0:
			usersdao_entity = Users.Users()
			for row in self.mysqlutil.cursor.fetchall():
				usersdao_entity.Id = str(row[0])
				usersdao_entity.UserName = str(row[1])
				usersdao_entity.PWD = str(row[2])
				usersdao_entity.UserType = str(row[3])
			self.mysqlutil.end()
		return usersdao_entity

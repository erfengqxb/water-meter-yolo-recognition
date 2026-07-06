import imp
from ..core import mysqlHelper
from ..entity import Imagelist
from .UsersDao import UsersDao
class ImagelistDao(object):
	def __init__(self):
		self.mysqlutil = mysqlHelper.MySqlHelper()


	def insert(self,datas):
		sql = "insert into imagelist (UserId,ImageName,CreateTime) value('" + str(datas.UserId) +"','" + str(datas.ImageName) +"','" + str(datas.CreateTime) +"');"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def update(self,datas):
		sql = "UPDATE imagelist SET UserId='"+str(datas.UserId)+"',ImageName='"+str(datas.ImageName)+"',CreateTime='"+str(datas.CreateTime)+"' WHERE Id="+str(datas.Id)+";"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def delete(self,id):
		sql = "DELETE FROM imagelist WHERE Id="+str(id)+";"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def select_all(self):
		sql    = "select * from imagelist";
		result =  self.mysqlutil.query(sql, "")
		lists  = []
		if result > 0:
			for row in self.mysqlutil.cursor.fetchall():
				imagelistdao_entity = Imagelist.Imagelist()
				imagelistdao_entity.Id = str(row[0])
				imagelistdao_entity.UserId = str(row[1])
				imagelistdao_entity.User   = UsersDao().select_single(str(row[1]))

				imagelistdao_entity.ImageName = str(row[2])
				imagelistdao_entity.CreateTime = str(row[3])
				lists.append(imagelistdao_entity)
			self.mysqlutil.end()
		return lists
	

	def select_all_select_all_byUserId(self,userId):
		sql    = "select * from imagelist where UserId='"+userId+"';";
		result =  self.mysqlutil.query(sql, "")
		lists  = []
		if result > 0:
			for row in self.mysqlutil.cursor.fetchall():
				imagelistdao_entity = Imagelist.Imagelist()
				imagelistdao_entity.Id = str(row[0])
				imagelistdao_entity.UserId = str(row[1])
				imagelistdao_entity.User   = UsersDao().select_single(str(row[1]))

				imagelistdao_entity.ImageName = str(row[2])
				imagelistdao_entity.CreateTime = str(row[3])
				lists.append(imagelistdao_entity)
			self.mysqlutil.end()
		return lists


	def select_single(self,id):
		sql    = "select * from imagelist where id= "+ str(id)+";"
		result =  self.mysqlutil.query(sql, "")
		imagelistdao_entity = None;
		if result > 0:
			imagelistdao_entity = Imagelist.Imagelist()
			for row in self.mysqlutil.cursor.fetchall():
				imagelistdao_entity.Id = str(row[0])
				imagelistdao_entity.UserId = str(row[1])
				imagelistdao_entity.User   = UsersDao().select_single(str(row[1]))
				
				imagelistdao_entity.ImageName = str(row[2])
				imagelistdao_entity.CreateTime = str(row[3])
			self.mysqlutil.end()
		return imagelistdao_entity

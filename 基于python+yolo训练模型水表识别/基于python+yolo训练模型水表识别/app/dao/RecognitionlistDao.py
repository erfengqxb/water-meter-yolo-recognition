from ..core import mysqlHelper
from ..entity import Recognitionlist,Imagelist,Users 
from ..dao import ImagelistDao,UsersDao 
class RecognitionlistDao(object):
	def __init__(self):
		self.mysqlutil = mysqlHelper.MySqlHelper()


	def insert(self,datas):
		sql = "insert into recognitionlist (ImageListId,UserId,RecognitionResult,RecongnitionTime) value('" + str(datas.ImageListId) +"','" + str(datas.UserId) +"','" + str(datas.RecognitionResult) +"','" + str(datas.RecongnitionTime) +"');"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def delete(self,id):
		sql = "DELETE FROM recognitionlist WHERE Id="+str(id)+";"
		self.mysqlutil.query(sql, "")
		self.mysqlutil.connent.commit()
		self.mysqlutil.end()


	def select_all(self):
		sql    = "select * from recognitionlist";
		result =  self.mysqlutil.query(sql, "")
		lists  = []
		if result > 0:
			for row in self.mysqlutil.cursor.fetchall():
				recognitionlistdao_entity = Recognitionlist.Recognitionlist()
				recognitionlistdao_entity.Id = str(row[0])
				recognitionlistdao_entity.UserId = str(row[1])
				recognitionlistdao_entity.ImageListId = str(row[2])
				
				recognitionlistdao_entity.Imagelist = ImagelistDao.ImagelistDao().select_single(str(row[2]))
				recognitionlistdao_entity.User     = UsersDao.UsersDao().select_single(str(row[1]))	

				recognitionlistdao_entity.RecognitionResult = str(row[4])
				recognitionlistdao_entity.RecongnitionTime = str(row[5])
				lists.append(recognitionlistdao_entity)
			self.mysqlutil.end()
		return lists

	
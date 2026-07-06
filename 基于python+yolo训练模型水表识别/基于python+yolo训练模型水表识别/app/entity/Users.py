import json

class Users(object): 
  
	"""description of class"""
	def __init__(self):
		self.Id = None
		self.UserName = None
		self.PWD = None
		self.UserType = None


	def users_encoder(self,obj):
		if isinstance(obj,Users):
			return {'Id':obj.Id,'UserName':obj.UserName,'PWD':obj.PWD,'UserType':obj.UserType,}
		return json.JSONEncoder.default(self,obj)
	
	def users_decoder(self,obj):
		users = None
		try:
			users          = Users()
			users.Id       = obj['Id']
			users.UserName = obj['UserName']
			users.PWD	   = obj['PWD']
			users.UserType = obj['UserType']
			
		except :
			return None
		return users
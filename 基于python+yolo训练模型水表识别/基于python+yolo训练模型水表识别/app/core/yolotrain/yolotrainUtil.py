import os
import re
import shutil
from unittest import expectedFailure

class YolotrainUtil(object):
    pass

    def __init__(self) -> None:
        self.img_file_path = None
        self.yolotrain_path = None
        self.yolotrain_result_path  = None
        self.yolotrain_weights_path = None



    def delete_folder_contents(self,folder):
        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print(f'Failed to delete {file_path}. Reason: {e}')

    def start_(self):
        self.yolotrain_weights_path = os.getcwd()+"\\app\\core\\yolotrain\\weights\\myweights.pt"
        self.yolotrain_path = os.getcwd()+"\\app\\core\\yolotrain\\yolov5\\"
        self.yolotrain_result_path = os.getcwd()+"\\app\\core\\yolotrain\\yolov5\\runs\\detect\\"
        
        # 输出命令的执行结果
        import subprocess
        result = ""

        try:
         
            result = subprocess.run(['cmd', '/c', 'python '+self.yolotrain_path+'detect_yolov5.py --weights '+self.yolotrain_weights_path+' --source '+self.img_file_path],  capture_output=True, text=True)
            output = os.popen(
                'python ' + self.yolotrain_path + 'detect_yolov5.py --weights ' + self.yolotrain_weights_path + ' --source ' + self.img_file_path).read()

            os.system("cls")
            #os.system('python ' + self.yolotrain_path + 'detect_yolov5.py --weights ' + self.yolotrain_weights_path + ' --source ' + self.img_file_path)
            os.system("cls")
            # 打印执行结果
            #Results saved to [1mapp\core\yolotrain\yolov5\runs\detect\exp2
            #stdout = re.findall("detect.+exp.+",result.stdout)
            #stderr = re.findall("detect.+exp.+",result.stderr)

            result = ""
            if len("123")>1:
                #exp = stderr[1][7:len(stderr[1])-4]


                exp  = "exp"
                temp = ""
            
                filename_with_extension = os.path.basename(self.img_file_path)
                filename, file_extension = os.path.splitext(filename_with_extension)
                result_path = self.yolotrain_result_path  + exp + "\\labels\\"+filename+".txt"
                with open(result_path, 'r') as file:
                    result = file.read()


            #print("执行结果:", result.stdout)
            #print("错误信息:", result.stderr)

            is_exist = os.path.exists(self.yolotrain_result_path + "\\exp")
            if is_exist:
                self.delete_folder_contents(self.yolotrain_result_path + "\\exp")
                os.rmdir(self.yolotrain_result_path + "\\exp")
        except Exception as e:
            result=""
            pass

        '''    
        if result == "":
            try:
                output = subprocess.check_output('python '+self.yolotrain_path+'detect_yolov5.py --weights '+self.yolotrain_weights_path+' --source '+self.img_file_path, shell=True,  text=True)
                result = ""
                if len(result)>1:
                    exp = stderr[1][7:len(stderr[1])-4]
                    temp = ""
            
                    filename_with_extension = os.path.basename(self.img_file_path)
                    filename, file_extension = os.path.splitext(filename_with_extension)
                    result_path = self.yolotrain_result_path  + exp + "\\labels\\"+filename+".txt"
                    with open(result_path, 'r') as file:
                        result = file.read()
            except Exception as e :
                pass


        if result == "":
            try:
                output = os.popen('python '+self.yolotrain_path+'detect_yolov5.py --weights '+self.yolotrain_weights_path+' --source '+self.img_file_path).read()
                
                result = ""
                if len(stderr)>1:
                    exp = stderr[1][7:len(stderr[1])-4]
                    temp = ""
            
                    filename_with_extension = os.path.basename(self.img_file_path)
                    filename, file_extension = os.path.splitext(filename_with_extension)
                    result_path = self.yolotrain_result_path  + exp + "\\labels\\"+filename+".txt"
                    with open(result_path, 'r') as file:
                        result = file.read()
            except :
                pass



            pass

        '''


        return result        

        pass
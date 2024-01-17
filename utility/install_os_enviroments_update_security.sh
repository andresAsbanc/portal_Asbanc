cd ./utility/install_os_enviroments_update_security/errorlog
for f in *.py
do
   cp -v "$f" ../../../env/lib/python3.6/site-packages/errorlog/"${f%.py}".py
done


python manage.py makemigrations
python manage.py migrate


cd ./utility/install_os_enviroments_update_security/useraudit
for f in *.py
do
   cp -v "$f" ../../../env/lib/python3.6/site-packages/useraudit/"${f%.py}".py
done


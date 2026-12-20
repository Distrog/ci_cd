import allure
import requests

url_get = "https://postman-echo.com/get"
url_post = "https://postman-echo.com/post"


@allure.epic("Postman Echo API")
@allure.feature("GET запросы")
@allure.story("Валидные запросы")
@allure.title("GET-запрос с query-параметрами")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_postman_url_with_query_params(postman_user_name):
    with allure.step("Отправить GET-запрос с query-параметрами"):
        response = requests.get(url_get, params=postman_user_name)
        body = response.json()

    with allure.step("Проверить статус-код 200 и соответствие query-параметров"):
        assert response.status_code == 200
        assert body["args"] == postman_user_name


@allure.epic("Postman Echo API")
@allure.feature("GET запросы")
@allure.story("Негативные проверки")
@allure.title("Отправка POST-запроса на эндпоинт /get")
@allure.severity(allure.severity_level.NORMAL)
def test_get_postman_url_with_incorrect_method():
    with allure.step("Отправить POST-запрос на URL для GET"):
        response = requests.post(url_get)

    with allure.step("Проверить статус-код 404 и пустое тело ответа"):
        assert response.status_code == 404
        assert response.text == ""


@allure.epic("Postman Echo API")
@allure.feature("GET запросы")
@allure.story("Валидные запросы")
@allure.title("GET-запрос с query-параметрами и JSON-телом")
@allure.severity(allure.severity_level.NORMAL)
def test_get_postman_url_with_query_params_and_body(postman_user_name, postman_body):
    with allure.step("Отправить GET-запрос с params и json"):
        response = requests.get(url_get, params=postman_user_name, json=postman_body)
        body = response.json()

    with allure.step("Проверить статус-код 200 и объединение параметров в args"):
        assert response.status_code == 200
        assert body["args"] == postman_user_name | postman_body


@allure.epic("Postman Echo API")
@allure.feature("POST запросы")
@allure.story("Валидные запросы")
@allure.title("POST-запрос с query-параметрами и JSON-телом")
@allure.severity(allure.severity_level.CRITICAL)
def test_post_postman_url_with_query_params_and_body(postman_user_name, postman_body):
    with allure.step("Отправить POST-запрос с params и json"):
        response = requests.post(url_post, params=postman_user_name, json=postman_body)
        body = response.json()

    with allure.step("Проверить статус-код 200, query-параметры и тело ответа"):
        assert response.status_code == 200
        assert body["args"] == postman_user_name
        assert body["data"] == postman_body


@allure.epic("Postman Echo API")
@allure.feature("POST запросы")
@allure.story("Загрузка файлов")
@allure.title("POST-запрос с отправкой файла test.txt")
@allure.severity(allure.severity_level.NORMAL)
def test_post_postman_url_with_file():
    with allure.step("Открыть файл test.txt и отправить POST-запрос"):
        with open("tests/test.txt", "rb") as file:
            files = {"document": file}
            response = requests.post(url_post, files=files)

    with allure.step("Проверить статус-код 200 и наличие файла в ответе"):
        assert response.status_code == 200
        assert "test.txt" in response.json()["files"]

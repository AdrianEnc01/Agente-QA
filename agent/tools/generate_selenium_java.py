
import os, re

def sanitize_id(tcid: str) -> str:
    return re.sub(r'[^A-Za-z0-9_]', '_', tcid)

POM_XML = """
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.adrian.qa</groupId>
  <artifactId>selenium-tests</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.source>17</maven.compiler.source>
    <maven.compiler.target>17</maven.compiler.target>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    <selenium.version>4.20.0</selenium.version>
    <testng.version>7.10.2</testng.version>
    <wdm.version>5.8.0</wdm.version>
  </properties>
  <dependencies>
    <dependency>
      <groupId>org.seleniumhq.selenium</groupId>
      <artifactId>selenium-java</artifactId>
      <version>${selenium.version}</version>
      <scope>test</scope>
    </dependency>
    <dependency>
      <groupId>org.testng</groupId>
      <artifactId>testng</artifactId>
      <version>${testng.version}</version>
      <scope>test</scope>
    </dependency>
    <dependency>
      <groupId>io.github.bonigarcia</groupId>
      <artifactId>webdrivermanager</artifactId>
      <version>${wdm.version}</version>
      <scope>test</scope>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-surefire-plugin</artifactId>
        <version>3.2.5</version>
        <configuration>
          <includes>
            <include>**/*Tests.java</include>
          </includes>
          <systemPropertyVariables>
            <CI>${env.CI}</CI>
          </systemPropertyVariables>
        </configuration>
      </plugin>
    </plugins>
  </build>
</project>
"""

BASE_TEST = """
package base;

import io.github.bonigarcia.wdm.WebDriverManager;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.testng.ITestResult;
import org.testng.annotations.*;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class BaseTest {
  protected WebDriver driver;

  @BeforeMethod
  public void setup() {
    WebDriverManager.chromedriver().setup();
    ChromeOptions opts = new ChromeOptions();
    if (System.getenv("CI") != null) {
      opts.addArguments("--headless=new","--no-sandbox","--disable-gpu");
    }
    driver = new ChromeDriver(opts);
    driver.manage().window().setSize(new org.openqa.selenium.Dimension(1366, 768));
  }

  @AfterMethod(alwaysRun = true)
  public void tearDown(ITestResult result) {
    try {
      if (!result.isSuccess()) {
        takeScreenshot(result.getName());
      }
    } finally {
      if (driver != null) driver.quit();
    }
  }

  protected void takeScreenshot(String name) {
    try {
      File src = ((TakesScreenshot) driver).getScreenshotAs(OutputType.FILE);
      String ts = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMdd_HHmmss"));
      Files.createDirectories(Paths.get("target", "screenshots"));
      File dest = new File("target/screenshots/" + name + "_" + ts + ".png");
      Files.copy(src.toPath(), dest.toPath());
      System.out.println("Screenshot guardado en: " + dest.getAbsolutePath());
    } catch (IOException e) {
      e.printStackTrace();
    }
  }
}
"""

LOGIN_PAGE = """
package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;
import org.openqa.selenium.support.PageFactory;

public class LoginPage {
  private WebDriver driver;

  @FindBy(name = "username")
  private WebElement username;

  @FindBy(name = "password")
  private WebElement password;

  @FindBy(css = "button[type='submit']")
  private WebElement btnLogin;

  public LoginPage(WebDriver driver) {
    this.driver = driver;
    PageFactory.initElements(driver, this);
  }

  public void open() {
    driver.get("https://opensource-demo.orangehrmlive.com/");
  }

  public void login(String user, String pass) {
    username.clear();
    username.sendKeys(user);
    password.clear();
    password.sendKeys(pass);
    btnLogin.click();
  }
}
"""

AUTH_TESTS_BASE = """
package tests;

import base.BaseTest;
import pages.LoginPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class AuthTests extends BaseTest {

  @Test(priority = 0, groups = {"P0", "auth", "EP"})
  public void TC_AUTH_LOGIN_EP_001_validLoginShowsDashboard() {
    LoginPage login = new LoginPage(driver);
    login.open();
    login.login("Admin", "admin123");
    boolean heading = driver.getPageSource().contains("Dashboard");
    Assert.assertTrue(heading, "Debe mostrarse 'Dashboard'");
  }
}
"""

TESTNG_XML = """
<!DOCTYPE suite SYSTEM "https://testng.org/testng-1.0.dtd" >
<suite name="Selenium Suite" verbose="1">
  <test name="Functional">
    <classes>
      <class name="tests.AuthTests"/>
    </classes>
  </test>
</suite>
"""


def write_java_project(project_root: str = 'selenium'):
  os.makedirs(f"{project_root}/src/test/java/base", exist_ok=True)
  os.makedirs(f"{project_root}/src/test/java/pages", exist_ok=True)
  os.makedirs(f"{project_root}/src/test/java/tests", exist_ok=True)
  with open(f"{project_root}/pom.xml", 'w', encoding='utf-8') as f: f.write(POM_XML)
  with open(f"{project_root}/testng.xml", 'w', encoding='utf-8') as f: f.write(TESTNG_XML)
  with open(f"{project_root}/src/test/java/base/BaseTest.java", 'w', encoding='utf-8') as f: f.write(BASE_TEST)
  with open(f"{project_root}/src/test/java/pages/LoginPage.java", 'w', encoding='utf-8') as f: f.write(LOGIN_PAGE)
  with open(f"{project_root}/src/test/java/tests/AuthTests.java", 'w', encoding='utf-8') as f: f.write(AUTH_TESTS_BASE)


def write_tests_from_cases(testcases: list, project_root: str = 'selenium'):
  path = f"{project_root}/src/test/java/tests/GeneratedTests.java"
  header = """
package tests;

import base.BaseTest;
import pages.LoginPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class GeneratedTests extends BaseTest {
"""
  body = []
  for tc in testcases:
    tcid = sanitize_id(tc.get('id', 'TC_XXX'))
    title = tc.get('title', '')
    technique = tc.get('technique', '')
    priority = tc.get('priority', 'P2')
    pri_value = { 'P0': 0, 'P1': 1, 'P2': 2, 'P3': 3 }.get(priority, 2)
    if 'auth' in (tc.get('coverage_tags') or []) or 'AUTH' in tcid.upper():
      method = f"""
  @Test(priority = {pri_value}, groups = {{"{priority}", "{technique}"}})
  public void {tcid}() {{
    // Generated from ISTQB case: {title}
    LoginPage login = new LoginPage(driver);
    login.open();
    // TODO: Mapear steps y data del test case a acciones de Page Objects
    login.login("Admin", "admin123");
    boolean heading = driver.getPageSource().contains("Dashboard");
    Assert.assertTrue(heading, "Expected Dashboard visible");
  }}
"""
      body.append(method)
  footer = "
}
"
  content = header + "
".join(body) + footer
  with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

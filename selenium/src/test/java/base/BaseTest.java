
package base;

import io.github.bonigarcia.wdm.WebDriverManager;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.testng.annotations.*;

public class BaseTest {
  protected WebDriver driver;
  @BeforeMethod
  public void setup() {
    WebDriverManager.chromedriver().setup();
    ChromeOptions opts = new ChromeOptions();
    if (System.getenv("CI") != null) opts.addArguments("--headless=new","--no-sandbox","--disable-gpu");
    driver = new ChromeDriver(opts);
    driver.manage().window().setSize(new org.openqa.selenium.Dimension(1366, 768));
  }
  @AfterMethod(alwaysRun = true)
  public void tearDown() {
    if (driver != null) driver.quit();
  }
}


package tests;

import base.BaseTest;
import pages.LoginPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class AuthTests extends BaseTest {
  @Test(priority = 0)
  public void TC_AUTH_LOGIN_EP_001_validLoginShowsDashboard() {
    LoginPage login = new LoginPage(driver);
    login.open();
    login.login("Admin","admin123");
    boolean heading = driver.getPageSource().contains("Dashboard");
    Assert.assertTrue(heading, "Debe mostrarse 'Dashboard'");
  }
}
